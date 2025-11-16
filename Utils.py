from networkx import Graph
import sys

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
        if not vertex_id in range(1, vertex_count + 1):
            return False

        return True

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

class CLiqueCoverClause:
    def __init__(self):
        self.last_iter_index = 0
        self.variables = []

    def add_variable(self, vertex_id: int):
        self.variables.append(vertex_id)

    def __iter__(self):
        self.last_iter_index = 0
        return self

    def __next__(self) -> str:
        if self.last_iter_index >= len(self.variables):
            raise StopIteration(
                "No more variables to iterate over."
            )

        variable = str(self.variables[self.last_iter_index])
        self.last_iter_index += 1
        return variable

class VariableIdParser:
    __vertex_count: int

    def __init__(self, vertex_count: int, max_clique_count: int):
        self.__vertex_count = vertex_count
        self.max_clique_count = max_clique_count

    def parse_variable_id(self, vertex_id: int, clique_id: int, literal_type: bool) -> int:
        assert vertex_id in range(1, self.__vertex_count + 1)
        assert clique_id in range(1, self.max_clique_count + 1)

        variable_id = (vertex_id - 1) * self.max_clique_count + clique_id

        if literal_type is False:
            variable_id *= -1

        return variable_id
    
    def clique_ids(self) -> iter:
        return range(1, self.max_clique_count + 1)