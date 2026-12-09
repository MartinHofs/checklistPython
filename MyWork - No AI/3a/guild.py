# Docstring - SKILL 3.3

import sys

from guildtools.dice import roll, roll_many
from guildtools.loot import split_loot, bonus_gold

# COMMANDS
COMMANDS = {
    "roll": roll,
    "many": roll_many,
    "split": split_loot,
    "today": lambda: __import__("datetime").date.today(), # SKILL 3.5
}
USAGE = "Usage: python guild.py roll SIDES | split TOTAL HEROES | today"

# main
def main():
    # SKILL 3.4
    if len(sys.argv) < 2:
        print(USAGE)
        sys.exit(1)

    com = sys.argv[1]
    if com not in COMMANDS:
        print(USAGE)
        sys.exit(1)

    try:
        args = [int(arg) for arg in sys.argv[2:]]
    except ValueError:
        print(USAGE)
        sys.exit(1)

    result = COMMANDS[com](*args)
    if com == "roll":
        print(f"Rolled a d{args[0]}: {result}")
    elif com == "split":
        print(f"All {args[1]} heroes each get {result} gold.")
    elif com == "today":
        print(f"Today is {result}.")


if __name__ == "__main__":
    main()