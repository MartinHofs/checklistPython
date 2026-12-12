import sqlite3
import os


# create_table
def create_table(db_path):
    with sqlite3.connect(db_path) as c: # SKILL 2.1
        cursor = c.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS heroes (
                id INTEGER PRIMARY KEY,
                name TEXT,
                role TEXT,
                level INTEGER
            )
            """
        )
        c.commit()
        c.close()

# add_hero
def add_hero(db_path, name, role, level):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute(
            "INSERT INTO heroes (name, role, level) VALUES (?, ?, ?)", (name, role, level) # SKILL 2.2
        )
        c.commit()
        c.close()

# heroes_by_level
def heroes_by_level(db_path):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute(
            "SELECT name, role, level FROM heroes ORDER BY level DESC, name ASC"
        )
        return cursor.fetchall()
    c.close()

# heroes_in_role
def heroes_in_role(db_path, role):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute(
            "SELECT name, level FROM heroes WHERE role = ? ORDER BY name ASC", (role,) # SKILL 2.3
        )
        return cursor.fetchall()
    c.close()

# average_level
def average_level(db_path):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute("SELECT AVG(level) FROM heroes") # SKILL 2.4
        result = cursor.fetchone()[0]
        c.close()
        return result if result is not None else 0

# count_by_role
def count_by_role(db_path):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute("SELECT role, COUNT(*) FROM heroes GROUP BY role") # SKILL 2.4
        return dict(cursor.fetchall())
    c.close()

# level_up
def level_up(db_path, name):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute("UPDATE heroes SET level = level + 1 WHERE name = ?", (name,)) # SKILL 2.6
        c.commit()
        c.close()

# retire
def retire(db_path, name):
    with sqlite3.connect(db_path) as c:
        cursor = c.cursor()
        cursor.execute("DELETE FROM heroes WHERE name = ?", (name,)) # SKILL 2.6
        c.commit()
        c.close()

# main
def main(db_path="guild.db"):
    create_table(db_path)
    add_hero(db_path, "Corwin", "Mage", 5)
    add_hero(db_path, "Elsbeth", "Mage", 4)
    add_hero(db_path, "Brenna", "Warrior", 3)
    add_hero(db_path, "Dax", "Rogue", 2)
    print("By Level:")
    for hero in heroes_by_level(db_path):
        print(f"{hero[0]} the {hero[1]}, Level {hero[2]}")
    print("Mages:")
    for hero in heroes_in_role(db_path, "Mage"):
        print(hero)
    print("AVG Level:", average_level(db_path))
    print("Count by Role:", count_by_role(db_path))
    level_up(db_path, "Dax")
    retire(db_path, "Brenna")
    print("After a level-up and a retirement:")
    for hero in heroes_by_level(db_path):
        print(f"{hero[0]} the {hero[1]}, Level {hero[2]}")


if __name__ == "__main__":
    if os.path.exists("guild.db"):
        os.remove("guild.db")
    main()