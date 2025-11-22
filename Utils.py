from networkx import Graph
import sys
import subprocess

class ApplicationException(Exception):
    pass

invalid_file_format_message = "Invalid input format."

class InputHandler:
    @staticmethod
    def __get_vertex_count() -> int:
        first_line = sys.stdin.readline()
        if not first_line:
            raise ApplicationException("Empty input provided.")

        stripped_line = first_line.strip().split()
        if len(stripped_line) != 1:
            raise ApplicationException(invalid_file_format_message)

        try:
            vertex_count = int(stripped_line[0])
            if vertex_count < 1:
                raise ApplicationException(invalid_file_format_message)
        except ValueError:
            raise ApplicationException(invalid_file_format_message)

        return vertex_count

    @staticmethod
    def __correct_vertex_id(vertex_id: int, vertex_count: int) -> bool:
        return vertex_id in range(1, vertex_count + 1)

    @staticmethod
    def __get_vertex_id(vertex: str) -> int:
        try:
            return int(vertex)
        except ValueError:
            raise ApplicationException(invalid_file_format_message)

    @staticmethod
    def __add_line_to_graph(graph: Graph, line: str, vertex_count: int) -> None:
        line_parts = line.strip().split()
        if not line_parts:
            return

        first_vertex = line_parts[0].strip(":")
        first_vertex_id = InputHandler.__get_vertex_id(first_vertex)
        if not InputHandler.__correct_vertex_id(first_vertex_id, vertex_count):
            raise ApplicationException(invalid_file_format_message)

        if len(line_parts) == 1:
            return

        for vertex in line_parts[1:]:
            vertex_id = InputHandler.__get_vertex_id(vertex)
            if not InputHandler.__correct_vertex_id(vertex_id, vertex_count):
                raise ApplicationException(invalid_file_format_message)

            graph.add_edge(first_vertex_id, vertex_id)

    @staticmethod
    def read_input() -> Graph:
        vertex_count = InputHandler.__get_vertex_count()

        graph = Graph()
        graph.add_nodes_from(range(1, vertex_count + 1))

        for line in sys.stdin.readlines():
            InputHandler.__add_line_to_graph(graph, line, vertex_count)

        return graph

class Clause:
    def __init__(self):
        self.variables = list[int]()

    def add_literal(self, literal: int) -> None:
        assert literal != 0
        self.variables.append(literal)

    def __iter__(self) -> iter:
        return iter(self.variables)

class Literal:
    def __init__(self, literal_type: bool, vertex_id: int, clique_id: int):
        self.literal_type = literal_type
        self.vertex_id = vertex_id
        self.clique_id = clique_id

class VariableCoder:
    def __init__(self, vertex_count: int, max_clique_count: int):
        self.vertex_count = vertex_count
        self.max_clique_count = max_clique_count

    def variable_type_count(self) -> int:
        return self.vertex_count * self.max_clique_count

    def encode(self, vertex_id: int, clique_id: int, literal_type: bool) -> int:
        assert vertex_id in range(1, self.vertex_count + 1)
        assert clique_id in range(1, self.max_clique_count + 1)
        return ((vertex_id - 1) * self.max_clique_count + clique_id) * (-1 if literal_type is False else 1)

    def decode(self, variable: int) -> Literal:
        literal_type = variable > 0
        variable = abs(variable)
        clique = variable % self.max_clique_count
        if clique == 0:
            clique = self.max_clique_count

        vertex_id = (variable - clique) // self.max_clique_count + 1

        return Literal(literal_type, vertex_id, clique)

class ClauseFactory:
    def __init__(self, encoder: VariableCoder):
        self.__encoder = encoder
        self.current_clause = Clause()
        self.processed_variable_count = 0

    def add_to_clause(self, vertex_id: int, clique_id: int, literal_type: bool) -> None:
        self.processed_variable_count += 1
        encoded_literal = self.__encoder.encode(vertex_id, clique_id, literal_type)
        self.current_clause.add_literal(encoded_literal)
    
    def clique_ids(self) -> iter:
        return range(1, self.__encoder.max_clique_count + 1)

    def take_current_clause(self) -> Clause:
        clause = self.current_clause
        self.current_clause = Clause()
        return clause

class Statistics:
    def __init__(self, variable_count: int, clause_count: int, taken_time_s: float):
        self.variable_count = variable_count
        self.clause_count = clause_count
        self.taken_time_s = taken_time_s

class StatsHandler:
    def __init__(self, output_path: str):
        self.output_path = open(output_path, "w")

    def write_stats(self, statistics: Statistics, clique_count: int) -> None:
        self.output_path.write(f"clique count: {clique_count};"
                               f" variable count: {statistics.variable_count};"
                               f" clause count: {statistics.clause_count};"
                               f" taken time: {statistics.taken_time_s} s\n")
    def close(self) -> None:
        self.output_path.close()

class SAT_Solver:
    def __init__(self, relative_solver_path: str, cnf_output_relative_path: str, verbosity: int, solver_output: str):
        self.solver_path = relative_solver_path
        self.cnf_output_path = cnf_output_relative_path
        self.verbosity = str(verbosity)
        self.solver_output = open(solver_output, "w")

    def __write_cnf_to_file(self, cnf: list[Clause], variable_type_count: int) -> None:
        with open(self.cnf_output_path, "w") as file:
            file.write(f"p cnf {variable_type_count} {len(cnf)}\n")
            for clause in cnf:
                file.write(f"{' '.join(map(str, clause))} 0\n")

    def try_get_model(self, cnf: list[Clause], variable_type_count: int) -> list[int] | None:
        self.__write_cnf_to_file(cnf, variable_type_count)
        result = subprocess.run([f"./{self.solver_path}", "-model", "-verb=" + self.verbosity,
                                 self.cnf_output_path], stdout=subprocess.PIPE)

        for line in result.stdout.decode("utf-8").splitlines():
            print(line, file=self.solver_output)

        if result.returncode == 20:
            return None

        model = []
        for line in result.stdout.decode('utf-8').split('\n'):
            if line.startswith("v"):  # there might be more lines of the model, each starting with 'v'
                vars = line.split(" ")
                vars.remove("v")
                model.extend(int(v) for v in vars)
        model.remove(0)  # 0 is the end of the model, just ignore it

        return model

    def close(self):
        self.solver_output.close()