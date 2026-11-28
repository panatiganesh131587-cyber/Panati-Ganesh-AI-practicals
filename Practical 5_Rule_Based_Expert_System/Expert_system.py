"""Practical 5: A small rule-based computer troubleshooting expert system."""


def ask_yes_no(question):
    """Keep asking until the user enters yes or no."""
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please type yes or no.")


# Each rule has a name, the facts it needs, and the advice it gives.
RULES = [
    {
        "name": "Power adapter may not be connected",
        "conditions": {"power_light": False, "charger_connected": False},
        "advice": "Connect the charger securely and try turning the computer on again.",
    },
    {
        "name": "Possible display problem",
        "conditions": {
            "power_light": True,
            "fan_running": True,
            "screen_visible": False,
        },
        "advice": "Check screen brightness and the display cable. Try an external monitor.",
    },
    {
        "name": "Internet connection problem",
        "conditions": {"internet_works": False},
        "advice": "Check Wi-Fi, restart the router, and reconnect to the network.",
    },
    {
        "name": "Low storage may be slowing the computer",
        "conditions": {"computer_slow": True, "storage_full": True},
        "advice": "Remove unused files or applications and keep some free disk space.",
    },
    {
        "name": "General performance check is suggested",
        "conditions": {"computer_slow": True, "storage_full": False},
        "advice": "Close unused applications and check which programs use most memory.",
    },
]


def run_expert_system(facts):
    """Fire every rule whose conditions match the collected facts."""
    matched_rules = []
    for rule in RULES:
        conditions_match = all(
            facts.get(fact_name) == expected_value
            for fact_name, expected_value in rule["conditions"].items()
        )
        if conditions_match:
            matched_rules.append(rule)
    return matched_rules


def main():
    print("PRACTICAL 5 - RULE-BASED EXPERT SYSTEM")
    print("Answer a few questions about the computer. This is a learning demo.\n")

    questions = {
        "power_light": "Is the computer's power light on?",
        "charger_connected": "Is the charger connected properly?",
        "fan_running": "Can you hear the fan running?",
        "screen_visible": "Can you see anything on the screen?",
        "internet_works": "Is the internet connection working?",
        "computer_slow": "Is the computer running slowly?",
        "storage_full": "Is the storage almost full?",
    }

    facts = {}
    for fact_name, question in questions.items():
        facts[fact_name] = ask_yes_no(question)

    results = run_expert_system(facts)
    print("\nExpert system result")
    print("-" * 44)
    if results:
        for number, rule in enumerate(results, start=1):
            print(str(number) + ". " + rule["name"])
            print("   Advice:", rule["advice"])
    else:
        print("No specific rule matched the answers.")
        print("Try restarting the computer and checking its cables and updates.")

    print("\nNote: This is a basic educational expert system, not a repair diagnosis.")


if __name__ == "__main__":
    main()
