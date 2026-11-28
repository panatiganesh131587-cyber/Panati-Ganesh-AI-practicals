"""Practical 9: Find a Blocks World plan using STRIPS operators and BFS."""

from collections import deque


def make_action(name, preconditions, add_effects, delete_effects):
    """Store one STRIPS action as a small dictionary."""
    return {
        "name": name,
        "pre": frozenset(preconditions),
        "add": frozenset(add_effects),
        "delete": frozenset(delete_effects),
    }


def available_actions(state, blocks):
    """Generate all legal pickup, putdown, stack and unstack actions."""
    actions = []
    for block in blocks:
        if {"ontable(" + block + ")", "clear(" + block + ")", "handempty"} <= state:
            actions.append(make_action(
                "Pick up " + block,
                ["ontable(" + block + ")", "clear(" + block + ")", "handempty"],
                ["holding(" + block + ")"],
                ["ontable(" + block + ")", "clear(" + block + ")", "handempty"],
            ))

        if "holding(" + block + ")" in state:
            actions.append(make_action(
                "Put down " + block,
                ["holding(" + block + ")"],
                ["ontable(" + block + ")", "clear(" + block + ")", "handempty"],
                ["holding(" + block + ")"],
            ))

        for support in blocks:
            if block == support:
                continue
            if "holding(" + block + ")" in state and "clear(" + support + ")" in state:
                actions.append(make_action(
                    "Stack " + block + " on " + support,
                    ["holding(" + block + ")", "clear(" + support + ")"],
                    ["on(" + block + "," + support + ")", "clear(" + block + ")", "handempty"],
                    ["holding(" + block + ")", "clear(" + support + ")"],
                ))

            if {
                "on(" + block + "," + support + ")",
                "clear(" + block + ")",
                "handempty",
            } <= state:
                actions.append(make_action(
                    "Unstack " + block + " from " + support,
                    ["on(" + block + "," + support + ")", "clear(" + block + ")", "handempty"],
                    ["holding(" + block + ")", "clear(" + support + ")"],
                    ["on(" + block + "," + support + ")", "clear(" + block + ")", "handempty"],
                ))

    return actions


def apply_action(state, action):
    """Apply an action's delete and add effects to a state."""
    return frozenset((set(state) - set(action["delete"])) | set(action["add"]))


def find_plan(initial_state, goal, blocks):
    """Use breadth-first search through states to find a shortest action plan."""
    initial_state = frozenset(initial_state)
    queue = deque([initial_state])
    parent = {initial_state: None}
    action_used = {}
    expanded = 0

    while queue:
        state = queue.popleft()
        expanded += 1
        if goal <= state:
            plan = []
            current = state
            while parent[current] is not None:
                plan.append(action_used[current])
                current = parent[current]
            plan.reverse()
            return plan, expanded

        for action in available_actions(state, blocks):
            if action["pre"] <= state:
                new_state = apply_action(state, action)
                if new_state not in parent:
                    parent[new_state] = state
                    action_used[new_state] = action["name"]
                    queue.append(new_state)

    return None, expanded


def main():
    print("PRACTICAL 9 - STRIPS BLOCKS WORLD PLANNING")
    blocks = ["A", "B", "C"]

    # Initially C is on A, while B and the stack are on the table.
    initial_state = {
        "ontable(A)", "ontable(B)", "on(C,A)",
        "clear(C)", "clear(B)", "handempty",
    }
    goal = {"on(A,B)", "ontable(B)", "ontable(C)"}

    print("Initial facts:", ", ".join(sorted(initial_state)))
    print("Goal facts   :", ", ".join(sorted(goal)))
    plan, expanded = find_plan(initial_state, goal, blocks)

    if plan is None:
        print("No plan was found.")
    else:
        print("\nPlan found:")
        for step, action_name in enumerate(plan, start=1):
            print("{}. {}".format(step, action_name))
        print("\nNumber of states expanded:", expanded)
        print("Goal achieved:", plan is not None)


if __name__ == "__main__":
    main()
