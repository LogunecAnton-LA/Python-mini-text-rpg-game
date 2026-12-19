from characters import Player
from items import Weapon
from world import Menu


# WEAPONS

fists = Weapon("Fists", 9, 12, 5, 1.15, 0, "Ability: None")


# HERO

hero = Player("", 100, 100, fists, "Monster Hunter")

def main():
    # PLAYER NAME

    forbiddenNames = ["admin", "system", "bot", "player", "user", "error", "null", "boss", "monster", "demon", "king", "god", "game", "rpg", "quest", "level", "npc", "cheater"]
    while True:
        hero_name = input("\nEnter your nickname: ").strip()
        if len(hero_name) < 3 or len(hero_name) > 12:
            print("\nError: Nickname is too short or too long")
            continue
        if not hero_name.isalnum():
            print("\nError: Only letters and numbers are allowed")
            continue
        if hero_name.lower() in forbiddenNames:
            print("\nError: This name is forbidden")
            continue
        else:
            hero.nickname = hero_name
            break


    # MENU 

    input("\nPress enter to start the game: ")  
    menu = Menu(hero)
    menu.run()
if __name__ == "__main__":
    main()