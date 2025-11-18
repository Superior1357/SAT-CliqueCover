#!/usr/bin/env python3
import sys

import networkx
from networkx import Graph
from networkx import complement

from Utils import InputHandler, ApplicationException, Clause, ClauseFactory, SAT_Solver, VariableCoder

def report_error(msg: str) -> None:
    print(f"Error: {msg}", file=sys.stderr)

def every_vertex_in_a_clique_cnf(graph: Graph, clause_factory: ClauseFactory) -> list[Clause]:
    cnf = list[Clause]()

    for vertex in graph.nodes:
        for clique_id in clause_factory.clique_ids():
            clause_factory.add_to_clause(vertex, clique_id, True)

        cnf.append(clause_factory.take_current_clause())

    return cnf

def not_connected_vertices_not_in_the_same_clique_cnf(graph: Graph, clause_factory: ClauseFactory) -> list[Clause]:
    cnf = list[Clause]()
    complement_graph = complement(graph)

    for edge in complement_graph.edges:
        vertex_1 = edge[0]
        vertex_2 = edge[1]

        for clique_id in clause_factory.clique_ids():
            clause_factory.add_to_clause(vertex_1, clique_id, False)
            clause_factory.add_to_clause(vertex_2, clique_id, False)

            cnf.append(clause_factory.take_current_clause())

    return cnf

def every_vertex_at_most_one_clique_cnf(graph: Graph, clause_factory: ClauseFactory, max_clique_count: int) -> list[Clause]:
    cnf = list[Clause]()

    for vertex in graph.nodes:
        for clique1 in range(1, max_clique_count + 1):
            for clique2 in range(clique1 + 1, max_clique_count + 1):
                clause_factory.add_to_clause(vertex, clique1, False)
                clause_factory.add_to_clause(vertex, clique2, False)

                cnf.append(clause_factory.take_current_clause())

    return cnf

def find_vertex_cover(graph: Graph, sat_solver: SAT_Solver) -> None:
    model = None
    coder = None

    for clique_count in range(1, graph.number_of_nodes() + 1):
        coder = VariableCoder(graph.number_of_nodes(), clique_count)
        clause_factory = ClauseFactory(coder)

        cnf1 = every_vertex_in_a_clique_cnf(graph, clause_factory)
        cnf2 = every_vertex_at_most_one_clique_cnf(graph, clause_factory, clique_count)
        cnf3 = not_connected_vertices_not_in_the_same_clique_cnf(graph, clause_factory)

        cnf = cnf1 + cnf2 + cnf3
        model = sat_solver.try_get_model(cnf, coder.variable_type_count())
        if model is not None:
            break

    for variable in model:
        literal = coder.decode(variable)

        if literal.literal_type is False:
            continue

        print(f"vertex: {literal.vertex_id} in clique {literal.clique_id}", file=sys.stdout)

"""
Clique problem solver.
Reads the input (graph) from stdin and reports the result to stdout.
"""
def main() -> int:
    try:
        graph = InputHandler.read_input()
    except ApplicationException as e:
        report_error(str(e))
        return 1

    solver_path = "exes/glucose"
    output_path = "cnf_output/testing_cng"

    sat_solver = SAT_Solver(solver_path, output_path)
    find_vertex_cover(graph, sat_solver)
    return 0

if __name__ == "__main__":
    sys.exit(main())