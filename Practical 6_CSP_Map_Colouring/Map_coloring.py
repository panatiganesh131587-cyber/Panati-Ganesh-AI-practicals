"""Practical 6: Solve the Australia map-colouring CSP with backtracking."""

REGIONS = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": [],  # Tasmania has no land border with the mainland regions.
}
COLORS = ["Red", "Green", "Blue"]


def legal_colors(region, assignment):
    """Return colours that do not conflict with already-coloured neighbours."""
    used_by_neighbours = {
        assignment[neighbour]
        for neighbour in REGIONS[region]
        if neighbour in assignment
    }
    return [color for color in COLORS if color not in used_by_neighbours]


def choose_next_region(assignment):
    """Use the MRV rule: choose the unassigned region with fewest options."""
    unassigned = [region for region in REGIONS if region not in assignment]
    return min(unassigned, key=lambda region: len(legal_colors(region, assignment)))


def forward_checking(assignment):
    """Check that every unassigned region still has at least one legal colour."""
    for region in REGIONS:
        if region not in assignment and not legal_colors(region, assignment):
            return False
    return True


def backtracking_search(assignment=None, counter=None):
    if assignment is None:
        assignment = {}
    if counter is None:
        counter = [0]

    if len(assignment) == len(REGIONS):
        return assignment.copy(), counter[0]

    region = choose_next_region(assignment)
    for color in legal_colors(region, assignment):
        counter[0] += 1
        assignment[region] = color

        # Consistency check plus forward checking before going deeper.
        if forward_checking(assignment):
            solution, _ = backtracking_search(assignment, counter)
            if solution is not None:
                return solution, counter[0]

        del assignment[region]

    return None, counter[0]


def main():
    print("PRACTICAL 6 - MAP COLOURING CSP")
    solution, attempts = backtracking_search()

    if solution is None:
        print("No valid colouring was found.")
        return

    print("A valid colouring is:")
    for region in REGIONS:
        print("  {:<4} -> {}".format(region, solution[region]))

    print("\nColour assignments tried:", attempts)
    print("Consistency check: neighbouring regions have different colours.")


if __name__ == "__main__":
    main()
