# Count Rooms
def count_rooms(cave):
    """Counts the room itself and every room reachable through its tunnels."""
    count = 1
    for room in cave["tunnels"]: # SKILL 5.1 - Implicit (If empty, it doesn't run)
        count += count_rooms(room) # SKILL 5.2 / 5.3
    return count

# Total Gold
def total_gold(cave):
    """Adds the gold of the room and of every room reachable through its tunnels."""
    total = cave["gold"]
    for room in cave["tunnels"]: # SKILL 5.1 - Implicit (If empty, it doesn't run)
        total += total_gold(room) # SKILL 5.2 / 5.3
    return total

# Find Room
def find_room(cave, name):
    """Looks for the room called 'name' in this room or anywhere below it."""
    if cave["name"] == name: # SKILL 5.1
        return cave
    for room in cave["tunnels"]:  # SKILL 5.1 - Implicit (Dead end: loop skipped)
        found = find_room(room, name) # SKILL 5.2
        if found is not None:
            return found
    return None
    # SKILL 5.4 - If the cave's name matches the name, it sends it all the way back to the Found value and sends it. Otherwise, it returnes None.

# Depth
def depth(cave):
    """How many rooms long the longest path is, counting the room itself."""
    if not cave["tunnels"]: # SKILL 5.1
        return 1
    max_depth = 0
    for room in cave["tunnels"]:
        max_depth = max(max_depth, depth(room)) # SKILL 5.2
    return 1 + max_depth
    # SKILL 5.4 - It goes through each tunnel, but only keeps the highest depth.
    # SKILL 5.6 - A RecursionError runs if recurrsion occurs too many times without stopping. An example of something where a Loop is better is with a Massive List.

# CAVE MAP
CAVE_MAP = { # SKILL 5.5
    "name": "Entrance", "gold": 0, "tunnels": [
        {"name": "Mushroom Hall", "gold": 15, "tunnels": []},
        {"name": "Crystal Gallery", "gold": 40, "tunnels": [
            {"name": "Echo Chamber", "gold": 5, "tunnels": []},
            {"name": "Dragon's Den", "gold": 200, "tunnels": [
                {"name": "Hidden Vault", "gold": 500, "tunnels": []},
            ]},
        ]},
        {"name": "Flooded Pit", "gold": 0, "tunnels": []},
    ],
}

# Main
def main():
    print("Rooms:", count_rooms(CAVE_MAP))
    print("Gold:", total_gold(CAVE_MAP))
    print("Depth:", depth(CAVE_MAP))
    print(f"Found Room: {find_room(CAVE_MAP, 'Hidden Vault')['name']} with {find_room(CAVE_MAP, 'Hidden Vault')['gold']} gold")
    print(f"Missing Room: {find_room(CAVE_MAP, '???')}")


if __name__ == "__main__":
    main()