import random


def gen_player_achievements():
    archievments: tuple
    archievments = ("Crafting Genius", "Strategist", "World Savior",
                    "Speed Runner", "Survivor", "Master Explorer",
                    "Treasure Hunter", "Unstoppable", "First Steps",
                    "Collector Supreme", "Untouchable", "Sharp Mind",
                    "Boss Slayer")
    return set(
        random.choices(archievments,
                       k=random.randrange(
                           len(archievments))))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    i: int = 0
    Alice = gen_player_achievements()
    Bob = gen_player_achievements()
    Charlie = gen_player_achievements()
    Dylan = gen_player_achievements()
    archiev: list[tuple[str, set]] = [("Alice", Alice), ("Bob", Bob),
                                      ("Charlie", Charlie), ("Dylan", Dylan)]
    for part in archiev:
        print(f"Player {part[0]}: {part[1]}")
    print(
        f"All distinct achievements: "
        f"{set.union(Alice, Bob, Charlie, Dylan)}"
    )
    print(
        f"\nCommon achievements: "
        f"{set.intersection(Alice, Bob, Charlie, Dylan)}"
    )
    tmp: list[set] = []
    for part in archiev:
        for new in archiev:
            if new != part:
                tmp.append(new[1])
        print(
            f"Only {part[0]} has: "
            f"{part[1] - set.union(tmp[0], tmp[1], tmp[2])}")
        i += 1
    print("")
    for part in archiev:
        print(f"{part[0]} is missing:"
              f"{set.union(Alice, Bob, Charlie, Dylan) - part[1]}")
