#!/usr/bin/env python3

import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "move", "attack", "defend", "heal",
        "run", "jump", "eat", "sleep",
        "swim", "climb", "grab", "release",
        "use"
    ]

    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(
    events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        yield events.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===")

    generator = gen_event()

    for i in range(1000):
        player, action = next(generator)
        print(f"Event {i}: Player {player} did action {action}")

    events = [next(generator) for _ in range(10)]
    print(f"\nBuilt list of 10 events: {events}")

    for event in consume_event(events):
        print(f"\nGot event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
