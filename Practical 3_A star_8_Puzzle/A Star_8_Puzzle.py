"""Practical 3: Solve the 8-puzzle with A* and compare two heuristics."""

import heapq
import itertools

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (7, 2, 4, 5, 0, 6, 8, 3, 1)
GOAL_POSITION = {tile: index for index, tile in enumerate(GOAL)}


def misplaced_tiles(state):
    """Count tiles that are not in their goal position (ignore the blank)."""
    return sum(
        1 for index, tile in enumerate(state)
        if tile != 0 and tile != GOAL[index]
    )


def manhattan_distance(state):
    """Add each tile's horizontal and vertical distance from its goal."""
    distance = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        goal_index = GOAL_POSITION[tile]
        current_row, current_col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance


def get_neighbours(state):
    """Return all states reachable by one legal blank move."""
    blank = state.index(0)
    row, col = divmod(blank, 3)
    moves = []

    for row_change, col_change, move_name in [
        (-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")
    ]:
        new_row = row + row_change
        new_col = col + col_change
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col
            changed = list(state)
            changed[blank], changed[new_blank] = changed[new_blank], changed[blank]
            moves.append((tuple(changed), move_name))

    return moves


def a_star(start, heuristic):
    """Return (path, moves, expanded nodes) for the selected heuristic."""
    counter = itertools.count()
    frontier = [(heuristic(start), 0, next(counter), start)]
    best_g = {start: 0}
    parent = {start: None}
    move_used = {}
    expanded = 0

    while frontier:
        _, cost_so_far, _, state = heapq.heappop(frontier)
        if cost_so_far != best_g.get(state):
            continue

        expanded += 1
        if state == GOAL:
            path = []
            current = state
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            moves = [move_used[path[i]] for i in range(1, len(path))]
            return path, moves, expanded

        for next_state, move_name in get_neighbours(state):
            new_cost = cost_so_far + 1
            if new_cost < best_g.get(next_state, float("inf")):
                best_g[next_state] = new_cost
                parent[next_state] = state
                move_used[next_state] = move_name
                priority = new_cost + heuristic(next_state)
                heapq.heappush(
                    frontier, (priority, new_cost, next(counter), next_state)
                )

    return None, [], expanded


def print_board(state):
    for row in range(0, 9, 3):
        shown = [str(value) if value != 0 else "_" for value in state[row:row + 3]]
        print("  " + " ".join(shown))


def main():
    print("PRACTICAL 3 - A* SEARCH FOR THE 8-PUZZLE")
    print("Initial state:")
    print_board(START)

    for name, heuristic in [
        ("Misplaced-tile heuristic", misplaced_tiles),
        ("Manhattan-distance heuristic", manhattan_distance),
    ]:
        path, moves, expanded = a_star(START, heuristic)
        print("\n" + name)
        if path is None:
            print("No solution found.")
            continue
        print("Moves required :", len(moves))
        print("Nodes expanded :", expanded)
        print("Move sequence  :", " -> ".join(moves) if moves else "Already solved")
        print("Solution path:")
        for step, state in enumerate(path):
            print("Step", step)
            print_board(state)

    print("\nObservation: Manhattan distance is usually more informative because it")
    print("measures how far each tile is from its goal, not just whether it differs.")


if __name__ == "__main__":
    main()
