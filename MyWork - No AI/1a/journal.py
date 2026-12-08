import journal

# add_entry
def add_entry(path, place, gold):
    with open(path, "a") as newest_entry:
        newest_entry.write(f"{place},{gold}\n")

# read_entries
def read_entries(path):
    try:
        with open(path, "r") as entry:
            all_entries = []
            for line in entry:
                place, gold = line.strip().split(",")
                all_entries.append((place, int(gold)))
            return all_entries
    except FileNotFoundError:
        return []

# total_gold
def total_gold(path):
    return sum(gold for _, gold in read_entries(path))

# adding_entry - Original
def adding_entry(path, location, loot):
    try:
        gold = int(loot)
    except ValueError:
        print("That's not a number. Please type in a number.")
    else:
        if gold < 0:
            print("You can't lose gold! Type in a positive number.")
        else:
            journal.add_entry(path, location, loot)
            print(f"Here's the entry! - {location}, {gold}")
    finally:
        print("-----")

# view_entries - Original
def view_entries(path):
    entry_list = journal.read_entries(path)
    if not entry_list:
        print("There's nothing in the Journal.")
    else:
        for i, (place, gold) in enumerate(entry_list, start=1):
            print(f"{i}. {place}, {gold}")
        total_loot = journal.total_gold(path)
        print(f"Your total gold is {total_loot}.")

# main
def main(path="journal.txt"):
    while True:
        print("Expedition Journal")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Close Journal")
        pick = input("What do you want to do? ")

        if pick == "1":
            location = input("Where did you go? ")
            loot_found = input("How much gold did you find? ")
            journal.adding_entry(path, location, loot_found)

        elif pick == "2":
            journal.view_entries(path)

        elif pick == "3":
            print("The Journal has been closed.")
            break

        else:
            print("Please one of the choices (1, 2, or 3).")


if __name__ == "__main__":
    main(path="journal.txt")