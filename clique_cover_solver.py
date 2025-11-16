#!/usr/bin/env python3
import sys
import subprocess
from networkx import Graph
from networkx import complement

from Utils import InputHandler, ApplicationException, CLiqueCoverClause, VariableIdParser

def report_error(msg: str) -> None:
    print(f"Error: {msg}", file=sys.stderr)

def call_solver(cnf: list[CLiqueCoverClause]) -> subprocess.CompletedProcess:
    pass



def every_vertex_in_a_clique_cnf(graph: Graph, id_parser: VariableIdParser) -> list[CLiqueCoverClause]:
    cnf = list[CLiqueCoverClause]()

    for vertex in graph.nodes:
        clause = CLiqueCoverClause()
        for clique_id in id_parser.clique_ids():
            variable_id = id_parser.parse_variable_id(vertex, clique_id, True)
            clause.add_variable(variable_id)

        cnf.append(clause)

    return cnf

def not_connected_vertices_not_in_the_same_clique_cnf(graph: Graph, id_parser: VariableIdParser) -> list[CLiqueCoverClause]:
    cnf = list[CLiqueCoverClause]()
    complement_graph = complement(graph)

    for edge in complement_graph.edges:
        vertex_1 = edge[0]
        vertex_2 = edge[1]

        for clique_id in id_parser.clique_ids():
            variable_id_1 = id_parser.parse_variable_id(vertex_1, clique_id, False)
            variable_id_2 = id_parser.parse_variable_id(vertex_2, clique_id, False)

            clause = CLiqueCoverClause()
            clause.add_variable(variable_id_1)
            clause.add_variable(variable_id_2)

            cnf.append(clause)

    return cnf

def every_vertex_at_most_one_clique_cnf(graph: Graph, id_parser: VariableIdParser) -> list[CLiqueCoverClause]:
    cnf = list[CLiqueCoverClause]()

    for vertex in graph.nodes:
        for clique1 in range(1, id_parser.max_clique_count + 1):
            for clique2 in range(clique1 + 1, id_parser.max_clique_count + 1):
                variable_id_1 = id_parser.parse_variable_id(vertex, clique1, False)
                variable_id_2 = id_parser.parse_variable_id(vertex, clique2, False)
                clause = CLiqueCoverClause()

                clause.add_variable(variable_id_1)
                clause.add_variable(variable_id_2)

                cnf.append(clause)

    return cnf

def find_vertex_cover(graph: Graph) -> None:
    clique_count = 1 #TODO: for-loop until satisfying is found
    id_parser = VariableIdParser(graph.number_of_nodes(), clique_count)

    cnf1 = every_vertex_in_a_clique_cnf(graph, id_parser)
    cnf2 = every_vertex_at_most_one_clique_cnf(graph, id_parser)
    cnf3 = not_connected_vertices_not_in_the_same_clique_cnf(graph, id_parser)

    cnf = cnf1 + cnf2 + cnf3
    call_solver(cnf)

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

    find_vertex_cover(graph)
    return 0

if __name__ == "__main__":
    sys.exit(main())