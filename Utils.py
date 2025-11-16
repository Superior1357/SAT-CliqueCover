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
