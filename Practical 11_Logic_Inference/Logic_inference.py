"""Practical 11: Derive conclusions from propositional Horn-style rules."""


def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please enter yes or no.")


def forward_chaining(initial_facts, rules):
    """Repeatedly apply rules until no new facts can be derived."""
    known_facts = set(initial_facts)
    derivation_steps = []
    changed = True

    while changed:
        changed = False
        for conclusion, premises in rules:
            if premises <= known_facts and conclusion not in known_facts:
                known_facts.add(conclusion)
                derivation_steps.append((conclusion, sorted(premises)))
                changed = True

    return known_facts, derivation_steps


def main():
    print("PRACTICAL 11 - PROPOSITIONAL LOGIC INFERENCE")
    print("Example: rules for exam entry and borrowing a library book.\n")

    questions = {
        "registered": "Is the student registered?",
        "fees_paid": "Has the student paid the required fees?",
        "id_verified": "Has the student's identity been verified?",
        "library_member": "Is the student a library member?",
        "account_active": "Is the library account active?",
        "fine_paid": "Have outstanding library fines been cleared?",
    }

    initial_facts = {
        fact for fact, question in questions.items() if ask_yes_no(question)
    }

    rules = [
        ("exam_eligible", {"registered", "fees_paid"}),
        ("can_enter_exam_hall", {"exam_eligible", "id_verified"}),
        ("library_account_usable", {"library_member", "account_active"}),
        ("can_borrow_book", {"library_account_usable", "fine_paid"}),
    ]

    known_facts, steps = forward_chaining(initial_facts, rules)
    print("\nInitial facts:", ", ".join(sorted(initial_facts)) or "None")
    print("\nNew conclusions derived:")
    if steps:
        for number, (conclusion, premises) in enumerate(steps, start=1):
            print("{}. {} because {}".format(number, conclusion, " AND ".join(premises)))
    else:
        print("No new conclusion could be derived from the answers.")

    print("\nFinal facts:", ", ".join(sorted(known_facts)) or "None")
    print("Can enter exam hall:", "Yes" if "can_enter_exam_hall" in known_facts else "No")
    print("Can borrow a book  :", "Yes" if "can_borrow_book" in known_facts else "No")


if __name__ == "__main__":
    main()
