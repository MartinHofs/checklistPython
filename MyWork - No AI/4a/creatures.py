# Creature
class Creature:
    species = "creature" # SKILL 4.5

    # Constructor
    def __init__(self, name, health): # SKILL 4.1
        self.name = name
        self.health = health

    # Attack
    def attack(self):
        return 1

    # Describe
    def describe(self):
        return f"{self.name} the {self.species} ({self.health} HP)"

    # Take Damage
    def take_damage(self, damage):
        self.health = self.health - damage
        if self.health < 0:
            self.health = 0

    # Is Alive
    def is_alive(self):
        return self.health > 0

# Goblin
class Goblin(Creature): # SKILL 4.2
    species = "goblin"

    # Constructor
    def __init__(self, name):
        super().__init__(name, 20) # SKILL 4.3

    # Attack
    def attack(self): # SKILL 4.4
        return 4

# Dragon
class Dragon(Creature): # SKILL 4.2
    species = "dragon"
    
    # Constructor
    def __init__(self, name):
        super().__init__(name, 100) # SKILL 4.3
        self.breath = "fire"

    # Attack
    def attack(self): # SKILL 4.4
        return 20

    # Describe
    def describe(self):
        return super().describe() + f", breathing {self.breath}" # SKILL 4.4

# Slime
class Slime(Creature): # SKILL 4.2
    species = "slime"
    
    # Constructor
    def __init__(self, name):
        super().__init__(name, 8) # SKILL 4.3

# total attack
def total_attack(creatures): # SKILL 4.6
    total = 0
    for creature in creatures:
        total += creature.attack()
    return total

# main
def main():
    party = [
        Goblin("Grix"),
        Dragon("Smaug"),
        Slime("Blob"),
        Goblin("Snik")
    ]

    for creature in party:
        print(f"{creature.describe()} attacks for {creature.attack()}")

    print(f"Total attack: {total_attack(party)}")

    party[1].take_damage(30)
    print(party[1].describe())

    print(f"{party[0].name}'s health unchanged: {party[0].health}")


if __name__ == "__main__":
    main()