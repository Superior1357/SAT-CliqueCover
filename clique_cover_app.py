#!/usr/bin/env python3
import sys
from argparse import ArgumentParser
from networkx import Graph

from Utils import InputHandler, ApplicationException, SAT_Solver, Literal, StatsHandler
from clique_cover_solver import find_clique_cover

def print_output(output: list[Literal]) -> None:
    for literal in output:
        assert literal.literal_type is True
        print(f"vertex {literal.vertex_id} is in clique {literal.clique_id}", file=sys.stdout)

def find_minimal_clique_cover(graph: Graph, sat_solver: SAT_Solver, stats: StatsHandler) -> list[Literal]:
    for clique_count in range(1, graph.number_of_nodes() + 1):
        print(f"Trying clique count: {clique_count}", file=sys.stdout)
        model, statistics = find_clique_cover(graph, sat_solver, clique_count)
        stats.write_stats(statistics, clique_count)
        if model:
            return model

    assert False

"""
Clique problem solver.
Reads the input (graph) from stdin and reports the result to stdout.
"""
def main() -> int:
    parser = ArgumentParser()

    parser.add_argument("-o",
                        "--output",
                        default="output_files/last_cnf.cnf",
                        type=str,
                        help="Output path for CNF DIMACS, default: output_files/last_cnf.cnf")

    parser.add_argument(
        "-s",
        "--solver",
        default="exes/glucose",
        type=str,
        help=(
            "The glucose SAT solver exe to be used, default: exes/glucose"
        ),
    )

    parser.add_argument(
        "-v",
        "--verb",
        default=1,
        type=int,
        choices=range(0, 2),
        help=(
            "Verbosity of the SAT solver used, default: 1"
        ),
    )

    parser.add_argument(
        "-t",
        "--table",
        default="output_files/table.txt",
        type=str,
        help=(
            "Output path for statistics table, default: output_files/table.txt"
        ),
    )

    parser.add_argument("-i",
                        "--info",
                        default="output_files/sat_solver_output.txt",
                        type=str,
                        help=(
                            "Output path for sat solver output, default: output_files/sat_solver_output.txt"
                        )
                        )

    args = parser.parse_args()

    try:
        graph = InputHandler.read_input()
    except ApplicationException as e:
        print(e, file=sys.stderr)
        return 1

    sat_solver = SAT_Solver(args.solver, args.output, args.verb, args.info)
    stats = StatsHandler(args.table)

    print_output(find_minimal_clique_cover(graph, sat_solver, stats))

    sat_solver.close()
    stats.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())