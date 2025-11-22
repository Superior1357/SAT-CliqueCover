import time

from networkx import Graph
from networkx import complement

from Utils import Clause, ClauseFactory, SAT_Solver, VariableCoder, Literal, Statistics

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

def every_vertex_at_most_one_clique_cnf(graph: Graph, clause_factory: ClauseFactory, max_clique_count: int) -> list[
    Clause]:
    cnf = list[Clause]()

    for vertex in graph.nodes:
        for clique1 in range(1, max_clique_count + 1):
            for clique2 in range(clique1 + 1, max_clique_count + 1):
                clause_factory.add_to_clause(vertex, clique1, False)
                clause_factory.add_to_clause(vertex, clique2, False)

                cnf.append(clause_factory.take_current_clause())

    return cnf

def get_clique_cover_cnf(graph: Graph, clause_factory: ClauseFactory, max_clique_count: int) -> list[Clause]:
    cnf1 = every_vertex_in_a_clique_cnf(graph, clause_factory)
    cnf2 = every_vertex_at_most_one_clique_cnf(graph, clause_factory, max_clique_count)
    cnf3 = not_connected_vertices_not_in_the_same_clique_cnf(graph, clause_factory)

    return cnf1 + cnf2 + cnf3

def find_clique_cover(graph: Graph, sat_solver: SAT_Solver, clique_count: int) -> (list[Literal] | None, Statistics):
    coder = VariableCoder(graph.number_of_nodes(), clique_count)
    clause_factory = ClauseFactory(coder)

    time0 = time.perf_counter()

    cnf = get_clique_cover_cnf(graph, clause_factory, clique_count)
    sat_model = sat_solver.try_get_model(cnf, coder.variable_type_count())

    converted_model = None

    if sat_model:
        converted_model = [literal for literal in map(coder.decode, sat_model) if literal.literal_type is True]

    time1 = time.perf_counter()

    return converted_model, Statistics(clause_factory.processed_variable_count, len(cnf), time1 - time0)