class Creature: # Base class for all creatures
    species = "creature"

    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        return 1

    def describe(self):
        return f"{self.name} the {self.species} ({self.health} HP)"

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def is_alive(self):
        return self.health > 0

class Goblin(Creature): # A subclass of Creature
    species = "goblin"

    def __init__(self, name):
        super().__init__(name, 20)

    def attack(self):
        return 4

class Dragon(Creature): # A subclass of Creature
    species = "dragon"

    def __init__(self, name):
        super().__init__(name, 100)
        self.breath = "fire"

    def attack(self):
        return 20

    def describe(self):
        return super().describe() + f", breathing {self.breath}"

class Slime(Creature): # A subclass of Creature
    species = "slime"

    def __init__(self, name):
        super().__init__(name, 8)

def total_attack(creatures): # Function to calculate total attack of a list of creatures
    total = 0
    for creature in creatures:
        total += creature.attack()
    return total

def main():
    party = [
        Goblin("Grix"),
        Dragon("Smaug"),
        Slime("Blob"),
        Goblin("Snik")
    ] # This is a list of mixed creatures

    for creature in party: # Each Creature in the party, print its description and attack
        print(f"{creature.describe()} attacks for {creature.attack()}")

    print(f"Total attack: {total_attack(party)}") # This is the total attack of the party

    # Damage the dragon for 30, print its description again
    party[1].take_damage(30)
    print(party[1].describe())

    # Show that damage to one creature does not affect another
    print(f"{party[0].name}'s health unchanged: {party[0].health}")

if __name__ == "__main__":
    main()