#!/usr/bin/env python3
import sys
from networkx import Graph

from Classes import InputHandler, ApplicationException


def report_error(msg: str) -> None:
    print(f"Error: {msg}", file=sys.stderr)

def find_vertex_cover(graph: Graph) -> None:
    pass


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