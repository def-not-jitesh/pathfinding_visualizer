from state import State
from algorithms.utils import get_neighbours, mark_path_parents


def bfs():
    state = State()
    queue = []
    parents = {}
    visited = {}

    start = state.starting_node
    end = state.ending_node

    queue.append(start)
    parents[start] = None
    visited[start] = True

    while queue:
        current = queue.pop(0)

        if current == end:
            mark_path_parents(parents, current)
            return

        for neighbour in get_neighbours(current):
            if neighbour not in visited:
                queue.append(neighbour)
                visited[neighbour] = True
                parents[neighbour] = current

    print("no path found")
