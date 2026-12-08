#!/usr/bin/env python3

import random


def gen_player_achievements() -> set[str]:
    achievements = [
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Unstoppable",
        "Hidden Path Finder",
        "First Steps",
        "Collector Supreme",
        "Untouchable",
        "Sharp Mind",
        "Boss Slayer"
    ]

    count = random.randint(5, 9)
    return set(random.sample(achievements, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements()
    }

    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")

    all_achievements = set.union(*players.values())
    common = set.intersection(*players.values())

    print(f"\nAll distinct achievements: {all_achievements}")
    print(f"\nCommon achievements: {common}")

    for name, achievements in players.items():
        others = [
            other
            for player, other in players.items()
            if player != name
        ]
        other_achievements = set.union(*others)
        unique = set.difference(achievements, other_achievements)
        missing = set.difference(all_achievements, achievements)

        print(f"\nOnly {name} has: {unique}")
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
