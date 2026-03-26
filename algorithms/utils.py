from state import State


def get_neighbours(node):
    state = State()
    neighbours = []
    directions = [(0, 1), (-1, 0), (1, 0), (0, -1)]

    for d in directions:
        next_node = (node[0] + d[0], node[1] + d[1])
        r, c = next_node
        if 0 <= r < len(state.grid) and 0 <= c < len(state.grid[0]):
            if state.grid[r][c][1] != 1:  # not a wall
                neighbours.append(next_node)

    return neighbours


def mark_path_parents(parents, current):
    """Trace path back from end to start using parent map."""
    state = State()
    current = parents[current]
    while parents[current] is not None:
        state.clear.append(current)
        state.grid[current[0]][current[1]][1] = 7
        current = parents[current]


def mark_path_stack(stack):
    """Mark path from a DFS stack."""
    state = State()
    if len(stack) == 0:
        print("no path found")
        return

    # exclude start and end nodes
    for node in stack[1:-1]:
        state.grid[node[0]][node[1]][1] = 7
        state.clear.append(node)
