"""Practical 2: Compare BFS, DFS and Uniform-Cost Search on a weighted graph."""

from collections import deque
import heapq
import itertools

# Each edge stores (neighbour, travel cost).
GRAPH = {
    "A": [("B", 1), ("C", 4)],
    "B": [("A", 1), ("D", 2), ("E", 5)],
    "C": [("A", 4), ("D", 1), ("F", 3)],
    "D": [("B", 2), ("C", 1), ("G", 3)],
    "E": [("B", 5), ("G", 2)],
    "F": [("C", 3), ("G", 2)],
    "G": [("D", 3), ("E", 2), ("F", 2)],
}


def path_cost(path):
    """Add the edge costs along a path."""
    total = 0
    for current, following in zip(path, path[1:]):
        for neighbour, cost in GRAPH[current]:
            if neighbour == following:
                total += cost
                break
    return total


def breadth_first_search(start, goal):
    """Find a path with the fewest edges."""
    queue = deque([(start, [start])])
    visited = {start}
    expanded = 0

    while queue:
        node, path = queue.popleft()
        expanded += 1
        if node == goal:
            return path, path_cost(path), expanded

        for neighbour, _ in GRAPH[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, path + [neighbour]))

    return None, float("inf"), expanded


def depth_first_search(start, goal):
    """Find a path by going as deep as possible before backtracking."""
    stack = [(start, [start])]
    visited = set()
    expanded = 0

    while stack:
        node, path = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        expanded += 1

        if node == goal:
            return path, path_cost(path), expanded

        # Reverse keeps the left-most neighbour first with a LIFO stack.
        for neighbour, _ in reversed(GRAPH[node]):
            if neighbour not in visited:
                stack.append((neighbour, path + [neighbour]))

    return None, float("inf"), expanded


def uniform_cost_search(start, goal):
    """Find the lowest total-cost path using a priority queue."""
    counter = itertools.count()
    frontier = [(0, next(counter), start, [start])]
    best_cost = {start: 0}
    expanded = 0

    while frontier:
        cost_so_far, _, node, path = heapq.heappop(frontier)
        if cost_so_far != best_cost.get(node):
            continue

        expanded += 1
        if node == goal:
            return path, cost_so_far, expanded

        for neighbour, edge_cost in GRAPH[node]:
            new_cost = cost_so_far + edge_cost
            if new_cost < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_cost
                heapq.heappush(
                    frontier,
                    (new_cost, next(counter), neighbour, path + [neighbour]),
                )

    return None, float("inf"), expanded


def show_result(name, result):
    path, cost, expanded = result
    print("\n" + name)
    print("Path            :", " -> ".join(path) if path else "No path found")
    print("Total path cost :", cost)
    print("Nodes expanded  :", expanded)


def main():
    start, goal = "A", "G"
    print("PRACTICAL 2 - GRAPH SEARCH")
    print("Start node:", start, "| Goal node:", goal)
    show_result("Breadth-First Search (BFS)", breadth_first_search(start, goal))
    show_result("Depth-First Search (DFS)", depth_first_search(start, goal))
    show_result("Uniform-Cost Search (UCS)", uniform_cost_search(start, goal))
    print("\nObservation: BFS minimises the number of edges. UCS minimises total cost.")
    print("DFS depends on neighbour order and does not guarantee the cheapest path.")


if __name__ == "__main__":
    main()
