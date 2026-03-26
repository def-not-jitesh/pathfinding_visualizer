from state import State
from algorithms.utils import get_neighbours, mark_path_stack


def dfs():
    state = State()
    stack = []
    visited = {}

    start = state.starting_node
    end = state.ending_node

    stack.append(start)

    while stack:
        current = stack[-1]

        if current == end:
            mark_path_stack(stack)
            return

        unvisited = [n for n in get_neighbours(current) if n not in visited]

        if not unvisited:
            stack.pop()
        else:
            next_node = unvisited[0]
            stack.append(next_node)
            visited[next_node] = True

    print("no path found")
