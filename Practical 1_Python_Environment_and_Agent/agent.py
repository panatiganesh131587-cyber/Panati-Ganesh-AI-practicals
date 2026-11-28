"""Practical 1: Check the Python environment and run a simple reflex agent.

The toy environment has two rooms. A room can be clean or dirty. The agent
cleans the room it is standing in, moves to the other room when needed, and
stops when both rooms are clean.
"""

import platform
import sys


class VacuumWorld:
    """A tiny environment containing two rooms named A and B."""

    def __init__(self):
        self.rooms = {"A": "Dirty", "B": "Dirty"}
        self.agent_location = "A"

    def get_percept(self):
        """Return the agent location and the room conditions it can sense."""
        return self.agent_location, self.rooms.copy()

    def perform(self, action):
        """Apply one action and return a short description."""
        if action == "Clean":
            self.rooms[self.agent_location] = "Clean"
            return "Cleaned room " + self.agent_location

        if action == "Move":
            self.agent_location = "B" if self.agent_location == "A" else "A"
            return "Moved to room " + self.agent_location

        if action == "Stop":
            return "All rooms are clean. The agent stops."

        raise ValueError("Unknown action: " + action)

    def all_rooms_clean(self):
        return all(status == "Clean" for status in self.rooms.values())


class SimpleReflexAgent:
    """Choose an action using only the current percept."""

    def choose_action(self, percept):
        location, room_statuses = percept

        if room_statuses[location] == "Dirty":
            return "Clean"

        other_room = "B" if location == "A" else "A"
        if room_statuses[other_room] == "Dirty":
            return "Move"

        return "Stop"


def main():
    print("PRACTICAL 1 - PYTHON ENVIRONMENT AND SIMPLE REFLEX AGENT")
    print("Python version :", sys.version.split()[0])
    print("Operating system:", platform.system(), platform.release())
    print("Interpreter     :", sys.executable)
    print("-" * 58)

    world = VacuumWorld()
    agent = SimpleReflexAgent()

    step = 1
    while True:
        percept = world.get_percept()
        action = agent.choose_action(percept)
        result = world.perform(action)
        print("Step", step, "| Percept:", percept, "| Action:", action)
        print("       ", result)
        step += 1

        if action == "Stop":
            break

    print("Final room condition:", world.rooms)
    print("Goal reached:", world.all_rooms_clean())


if __name__ == "__main__":
    main()
