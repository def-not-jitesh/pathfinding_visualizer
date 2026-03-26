from queue import PriorityQueue
from state import State
from algorithms.utils import get_neighbours, mark_path_parents


def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar():
    state = State()
    pq = PriorityQueue()
    visited = {}
    parents = {}
    g_cost = {}

    start = state.starting_node
    end = state.ending_node

    g_cost[start] = 0
    parents[start] = None
    pq.put((manhattan_distance(start, end), start))

    while not pq.empty():
        _, current = pq.get()

        if current in visited:
            continue
        visited[current] = True

        if current == end:
            mark_path_parents(parents, current)
            return

        for neighbour in get_neighbours(current):
            if neighbour not in visited:
                new_g = g_cost[current] + 1
                if neighbour not in g_cost or new_g < g_cost[neighbour]:
                    g_cost[neighbour] = new_g
                    priority = new_g + manhattan_distance(neighbour, end)
                    pq.put((priority, neighbour))
                    parents[neighbour] = current

    print("no path found")
