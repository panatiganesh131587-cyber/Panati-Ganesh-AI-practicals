"""Practical 10: Learn state values and a policy with value iteration."""

ROWS = 4
COLS = 4
WALLS = {(1, 1)}
TERMINALS = {(0, 3): 1.0, (1, 3): -1.0}
ACTIONS = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}
GAMMA = 0.90
STEP_REWARD = -0.04


def is_inside(row, col):
    return 0 <= row < ROWS and 0 <= col < COLS


def move(state, action):
    """Move one cell; hitting a wall or boundary leaves the agent in place."""
    row, col = state
    row_change, col_change = ACTIONS[action]
    next_state = (row + row_change, col + col_change)

    if not is_inside(*next_state) or next_state in WALLS:
        return state
    return next_state


def value_iteration():
    states = [
        (row, col)
        for row in range(ROWS)
        for col in range(COLS)
        if (row, col) not in WALLS
    ]
    values = {state: 0.0 for state in states}

    for state, reward in TERMINALS.items():
        values[state] = reward

    iterations = 0
    while True:
        biggest_change = 0.0
        updated_values = values.copy()

        for state in states:
            if state in TERMINALS:
                continue

            best_future_value = max(
                values[move(state, action)] for action in ACTIONS
            )
            new_value = STEP_REWARD + GAMMA * best_future_value
            updated_values[state] = new_value
            biggest_change = max(biggest_change, abs(new_value - values[state]))

        values = updated_values
        iterations += 1
        if biggest_change < 0.0001:
            break

    return values, iterations


def extract_policy(values):
    policy = {}
    for state in values:
        if state in TERMINALS:
            policy[state] = "G" if TERMINALS[state] > 0 else "P"
            continue
        policy[state] = max(
            ACTIONS,
            key=lambda action: values[move(state, action)],
        )
    return policy


def print_grid(items, formatter):
    for row in range(ROWS):
        cells = []
        for col in range(COLS):
            state = (row, col)
            if state in WALLS:
                cells.append("#####")
            else:
                cells.append(formatter(items[state]))
        print(" ".join(cells))


def main():
    print("PRACTICAL 10 - VALUE ITERATION IN GRID WORLD")
    values, iterations = value_iteration()
    policy = extract_policy(values)

    print("Discount factor:", GAMMA, "| Step reward:", STEP_REWARD)
    print("Converged after", iterations, "iterations.\n")
    print("State values:")
    print_grid(values, lambda value: "{:5.2f}".format(value))
    print("\nBest-action policy (U=up, D=down, L=left, R=right):")
    print_grid(policy, lambda action: "  {}  ".format(action))
    print("\nG = goal terminal (+1), P = penalty terminal (-1), # = wall")


if __name__ == "__main__":
    main()
