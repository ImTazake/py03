#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}

    for argument in sys.argv[1:]:
        parts = argument.split(":")

        if len(parts) != 2 or not parts[0]:
            print(f"Error - invalid parameter '{argument}'")
            continue

        name = parts[0]

        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue

        try:
            inventory[name] = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")

    print(f"Got inventory: {inventory}")

    items = list(inventory.keys())
    print(f"Item list: {items}")

    total = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    for name, quantity in inventory.items():
        percentage = 0.0
        if total != 0:
            percentage = quantity / total * 100
        print(f"Item {name} represents {round(percentage, 1)}%")

    if inventory:
        most = items[0]
        least = items[0]

        for name in items[1:]:
            if inventory[name] > inventory[most]:
                most = name
            if inventory[name] < inventory[least]:
                least = name

        print(
            f"Item most abundant: {most} "
            f"with quantity {inventory[most]}"
        )
        print(
            f"Item least abundant: {least} "
            f"with quantity {inventory[least]}"
        )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
