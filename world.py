import random
import time

from items import Weapon, Armor, Potion
from characters import Goblin, Wolf, Boss


class Battle:

    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy

    def start(self):

        print(f"You see a {self.enemy.nickname}!")

        while self.player.is_alive() and self.enemy.is_alive():
            print("\n1.\tAttack\n2.\tHeal")
            choose_num = input("\nChoose: ")

            if choose_num == "1":
                self.player.attack(self.enemy)

                if self.enemy.is_alive():
                    self.enemy.attack(self.player) 

            elif choose_num == "2":
                self.player.heal()

            else:
                print("Unknown choice")
                continue

            self.player.process_effects()
        self.player.burn_turns = 0

        if self.player.is_alive():
            self.player.gold += self.enemy.gold
            print(f"{self.player.nickname} killed the {self.enemy.nickname}!")
            print(f"{self.player.nickname} took all of {self.enemy.nickname}'s gold({self.enemy.gold})!")
            self.enemy.gold = 0

        else:
            number = random.randint(8, 12)
            stolen_gold = min(self.player.gold, number)

            if stolen_gold == 0:
                print(f"{self.enemy.nickname} didn't steal any gold because {self.player.nickname}'s purse is empty")

            else:
                print(f"{self.enemy.nickname} robbed {stolen_gold} gold from {self.player.nickname}")
                self.player.gold -= stolen_gold


class Dungeon:

    LEVEL_NAMES = {
        1: "--=Goblin Woods: Outskirts=--",
        2: "--=Goblin Woods: Camp=--",
        3: "--=Goblin Woods: Chief's Tent=--",
        4: "--=Wolf Peaks: Foothills=--",
        5: "--=Wolf Peaks: Snowy Pass=--",
        6: "--=Wolf Peaks: Alpha's Den=--",
        7: "--=Undead Graveyard: Gates=--",
        8: "--=Misty Lands: Deep Fog=--",
        9: "--=Ancient Dimension: Rift=--",
        10: "--=Ancient Dimension: Throne Room=--",
    }

    def __init__(self, player):
        self.player = player
        self.level = 1
        self.max_level = 10
        self.unlocked_level = 1
        self.spawn_mobs()

    def spawn_mobs(self):

        bat = Weapon("Wooden Bat", 6, 9, 15, 1.25, 0, "Ability: None")
        fangs = Weapon("Sharp Fangs", 10, 14, 20, 1.35, 0, "Ability: None")
        cleaver = Weapon("Rusty Cleaver", 14, 19, 15, 1.40, 0, "Ability: None")
        claws = Weapon("Deadly claws", 20, 28, 40, 1.50, 0, "Ability: High crit chance")

        if self.level in (1, 2, 3):
            count = self.level + 1
            self.enemies = [
                Goblin("goblin", 45, 45, bat, level=self.level) for _ in range(count)
            ]

        elif self.level in (4, 5, 6):
            count = self.level - 2
            self.enemies = [
                Wolf("Wolf", 55, 55, fangs, level=self.level) for _ in range(count)
            ]

        elif self.level in (7, 8, 9):
            self.enemies = [
                Goblin("Goblin Raider", 65, 65, cleaver, level=self.level),
                Wolf("Dire Wolf", 70, 70, fangs, level=self.level),
                Goblin("Goblin Cutthroat", 65, 65, cleaver, level=self.level),
            ]

        else:
            self.enemies = [
                Boss("Demon", 350, 350, claws)
            ]

    def begin_fight(self):

        print(f"\n\t\t\t{self.get_location_name(self.level)}\nLevel of the dungeon: {self.level}")

        for enemy in self.enemies:  
            fight = Battle(self.player, enemy)
            fight.start()

            if not self.player.is_alive():
                print(f"\n\t\t--=You died to {enemy.nickname}")
                self.player.hp = 1
                self.spawn_mobs()
                return False
            
        else:
            print(f"{self.player.nickname} killed all monsters!")
            print(f"{self.level} level cleared!")

            if self.level == self.unlocked_level and self.unlocked_level < self.max_level:
                self.unlocked_level += 1

            self.player.hp = self.player.max_hp
            self.spawn_mobs()
            return True

    def get_location_name(self, level):

        return self.LEVEL_NAMES.get(level, "--=Soon..=--")

        
class Shop:

    def __init__(self, player):
        self.player = player
        self.restock_potions()
        self.restock_armors()
        self.restock_weapons()

    def restock_potions(self):

        self.potions = {
                "Heal Potion": [Potion("Heal potion", 10, "\nAbility: The potion heals a player for 15 to 20 HP"), Potion("Heal potion", 10, "\nAbility: The potion heals a player for 15 to 20 HP")],
        } 

    def restock_armors(self):

        self.armors = {
            "Iron Chestplate": [Armor("Iron chestplate", 5, 75, 75, 250, "\nAbility: The armor reduces incoming damage by 5")],
        }

    def restock_weapons(self):

        self.weapons = {
            "Knife": [Weapon("Knife", 14, 18, 5, 1.05, 15, "\nAbility: None")],
            "Dagger": [Weapon("Dagger", 18, 22, 7, 1.10, 100, "\nAbility: None")],
        }

    def _choose_shelf(self, item_dict, item_typ):

        names = list(item_dict.keys())
        print("\n")

        for idx, name in enumerate(names, start=1): 
            print(f"{idx}\t-\t--={name}=--")
        identify = input(f"\nIdentify the {item_typ} (enter number): ")

        if identify.isdigit():
            choice = int(identify)

            if choice >= 1 and choice <= len(names):
                key = names[choice - 1]
                return item_dict[key]
            
            else:
                print("Unknown choice")

        else:
            print("Enter a number")
        return None
    
    def buy_items(self):

        while True:
            print("\n\t\t--=Shop=--")
            shop_menu = {
               f"\n{1}": "Potion=-",
                    2: "Armor=-",
                    3: "Weapon=-",
                    4: "Back to menu=-"
            } 

            for number, name in shop_menu.items():
                print(f"{number}\t-\t{name}")
            shelf = None
            category = input("\nChoose a category: ")

            # POTION
            if category == "1":
                shelf = self._choose_shelf(self.potions, "potion")

            # ARMOR
            elif category == "2":
               shelf = self._choose_shelf(self.armors, "armor")

            # WEAPON
            elif category == "3":
                shelf = self._choose_shelf(self.weapons, "weapon")

            # LEAVE
            elif category == "4":
                break

            else:
                print("Unknown choice")
                continue

            if shelf is None:
                continue

            # IF ITEM IN SHOP
            if len(shelf) == 0:
                print("Sold out!")

            else:
                # BUY THE ITEM
                print(shelf[0])

                while True:
                    print("\nItem count:\t",len(shelf))
                    print(f"Your balance:\t{self.player.gold}")
                    print("\n1\t-\tBuy the item \n2\t-\tBack to shop")
                    choice = input("\nChoose: ")

                    if choice == "1":  

                        if len(shelf) == 0:
                            print("Sold out!")
                            break 

                        elif self.player.gold < shelf[0].price:
                            print(f"{self.player.nickname} doesn't have enough money for {shelf[0].name}!")

                        else:
                            item = shelf.pop(0)
                            self.player.buy_items(item)
                            print(f"You bought one {item.name}!")

                    elif choice == "2":
                        break   


class Menu:

    def __init__(self, player):
        self.player = player
        self.dungeon = Dungeon(self.player)
        self.shop = Shop(self.player)
        
    def run(self):
        print("\nBefore the game, check the shop for a weapon to buy.")

        while True:
            print("\n\t\t\t\t--=Menu=--")
            print("\n1\t-\tPlay")
            print("2\t-\tShop")
            print("3\t-\tPlayer stats")
            print("4\t-\tCampfire")
            print("5\t-\tExit")
            choice = input("\nChoose: ")

            # PLAY DUNGEON
            if choice == "1":

                if self.player.hp < int(self.player.max_hp * 0.5):
                    print("You need more hp!")
                    continue

                if self.choose_lvl():

                    if self.dungeon.begin_fight():
                        self.shop.restock_potions()

                        if self.player.armor is None:
                            self.shop.restock_armors()

            # SHOP
            elif choice == "2":
                self.shop.buy_items()

            # SHOW INVENTORY
            elif choice == "3":
                potion_text = ", ".join(item.name for item in self.player.inventory) or "Empty"
                
                if self.player.armor is None:
                    armor_text = "Empty"

                else:
                    armor_text = self.player.armor.name
                print(f"\nName of player: {self.player.nickname}\nHp: {self.player.hp}/{self.player.max_hp}\nWeapon: {self.player.weapon.name}\nInventory: {potion_text}\nArmor: {armor_text}\nGold: {self.player.gold}\nClass: Hunter")

            # Health
            elif choice == "4":

                if self.player.hp < int(self.player.max_hp * 0.5):

                    for sec in range(10, 0, -1):
                        print(f"Resting... {sec} left")
                        time.sleep(1)
                    self.player.hp = self.player.max_hp
                    print(f"You feel rested. Your hp is now: {self.player.hp}/{self.player.max_hp}")

                else:
                    print("You already have enough hp!")
                    continue

            # EXIT FROM GAME
            elif choice == "5":
                print("You left the game!")
                break

            else:
                print("Unknown choice")

    def choose_lvl(self):

        for lvl in range(1, self.dungeon.unlocked_level + 1):
            print(f"\n{lvl}\t-\t{self.dungeon.get_location_name(lvl)}")
        print("\n0\t-\tBack to menu")
        number = input("\nChoose: ")

        if number.isdigit():
            choice = int(number)

            if choice in range(1, self.dungeon.unlocked_level + 1):
                self.dungeon.level = choice
                self.dungeon.spawn_mobs()
                return True
            return False
