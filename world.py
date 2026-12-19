import random
import time

from items import Weapon, Armor, Potion
from characters import Goblin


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

    def __init__(self, player):
        self.player = player
        self.level = 1
        self.spawn_mobs()

    def spawn_mobs(self):
        bat = Weapon("Wooden Bat", 6, 9, 15, 1.25, 0, "Ability: None")
        self.enemies = [
            Goblin("goblin", 45, 45, bat, level=self.level),
            Goblin("goblin", 45, 45, bat, level=self.level),
            Goblin("goblin", 45, 45, bat, level=self.level)
        ]

    def begin_fight(self):
        print(f"Level of the dungeon: {self.level}")
        for enemy in self.enemies:  
            fight = Battle(self.player, enemy)
            fight.start()
            if not self.player.is_alive():
                print(f"\n\t\t--=You dead from {enemy.nickname}")
                self.player.hp = 1
                self.spawn_mobs()
                return False
        else:
            print(f"{self.player.nickname} killed all monster!")
            print(f"{self.level} level cleared!")
            self.level += 1
            self.player.hp = self.player.max_hp
            self.spawn_mobs()
            return True

        
class Shop:

    def __init__(self, player):
        self.player = player
        self.restock_potions()
        self.restock_armors()
        self.restock_weapons()

    def restock_potions(self):
        self.potions = {
                "Heal Potion": [Potion("Heal potion", 10, "\nAbility:\tThe potion heal a player from 15 to 20 HP points"), Potion("heal potion", 10, "\nAbility:\tThe potion heal a player from 15 to 20 HP points")],
        } 

    def restock_armors(self):
        self.armors = {
            "Iron Chestplate": [Armor("Iron chestplate", 5, 75, 75, 250, "\nAbility:\tThe armor reduces incoming damage by 5")],
        }

    def restock_weapons(self):
        self.weapons = {
            "Knife": [Weapon("Knife", 14, 18, 5, 1.05, 15, "\nAbility:\tNone")],
            "Dagger": [Weapon("Dagger", 18, 22, 7, 1.10, 100, "\nAbility:\tNone")],
        }

    def buy_items(self):
        while True:
            print("\n\t\t--=Shop=--")
            shop_menu = {
               f"\n{1}": "Potion=-",
                    2: "Armor=-",
                    3: "Weapon=-",
                    4: "Leave from shop=-"
            } 
            for number, name in shop_menu.items():
                print(f"{number}\t-\t{name}")
            potions_shelf = None
            armors_shelf = None
            weapons_shelf = None
            category = input("\nChoose a category: ")
            # POTION
            if category == "1":
                names = list(self.potions.keys())
                print("\n")
                for idx, name in enumerate(names, start=1): 
                    print(f"{idx}\t-\t--={name}=--")
                indetify = input("\nIndetify the potion (input number): ")
                if indetify == "1":
                    potions_shelf = self.potions["Heal Potion"]
                elif indetify == "2":
                # NEW POTION
                    print("Soon...")
                    continue
                else:
                    print("Unknown choice")
                    continue
                category = potions_shelf
            # ARMOR
            elif category == "2":
                names = list(self.armors.keys())
                print("\n")
                for idx, name in enumerate(names, start=1): 
                    print(f"{idx}\t-\t--={name}=--")
                indetify = input("\nIndetify the armor (input number): ")
                if indetify == "1":
                    armors_shelf = self.armors["Iron Chestplate"]
                elif indetify == "2":
                # NEW ARMOR
                    print("Soon...")
                    continue
                else:
                    print("Unknown choice")
                    continue
                category = armors_shelf
            # WEAPON
            elif category == "3":
                names = list(self.weapons.keys())
                print("\n")
                for idx, name in enumerate(names, start=1): 
                    print(f"{idx}\t-\t--={name}=--")
                indetify = input("\nIndetify the weapon (input number): ")
                if indetify == "1":
                    weapons_shelf = self.weapons["Knife"]
                elif indetify == "2":
                    weapons_shelf = self.weapons["Dagger"]
                elif indetify == "3":
                # NEW WEAPON
                    print("Soon...")
                    continue
                else:
                    print("Unknown choice")
                    continue
                category = weapons_shelf
            # LEAVE
            elif category == "4":
                break
            else:
                print("Unknown choice")
                continue 
            # IF ITEM IN SHOP
            if len(category) == 0:
                print("Sold out!")
            else:
                # BUY THE ITEM
                if category == potions_shelf:
                    print(f"\nName:\t\t{category[0].name}\nPrice:\t\t{category[0].price}{category[0].description}")
                elif category == armors_shelf:
                    print(f"\nName:\t\t{category[0].name}\nPrice:\t\t{category[0].price}\nDurabulity:\t{category[0].durability}/{category[0].max_durability}{category[0].description}")
                elif category == weapons_shelf:
                    print(f"\nName:\t\t{category[0].name}\nPrice:\t\t{category[0].price}\nMin. damage:\t{category[0].min_damage}\nMax. damage:\t{category[0].max_damage}\nCrit. damage:\t{category[0].critical_damage}%{category[0].description}")
                while True:
                    print("\nItem count:\t",len(category))
                    print(f"Your balance:\t{self.player.gold}")
                    print("\n1\t-\tBuy the item \n2\t-\tLeave to the shop")
                    choice = input("\nChoose: ")
                    if choice == "1":  
                        if len(category) == 0:
                            print("Sold out!")
                            break 
                        elif self.player.gold < category[0].price:
                            print(f"{self.player.nickname} doesn't have enough money for {category[0].name}!")
                        else:
                            item = category.pop(0)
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
        print("\nBefor the game you have in shop one weapon to buy.")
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
                if self.dungeon.begin_fight():
                    self.shop.restock_potions()
                    self.shop.restock_weapons()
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
                print(f"\nName of player: {self.player.nickname} \nHp of player: {self.player.hp}/{self.player.max_hp} \nWeapon of player: {self.player.weapon.name} \nInventory: {potion_text} \nGold: {self.player.gold} \nArmor: {armor_text}")
            # Health
            elif choice == "4":
                if self.player.hp < int(self.player.max_hp * 0.5):
                    for sec in range(30, 0, -1):
                        print(f"Resting... {sec} left")
                        time.sleep(1)
                    self.player.hp = self.player.max_hp
                    print(f"You feel rested. Your hp is now: {self.player.hp}/{self.player.max_hp}")
                else:
                    print("You have already enough hp!")
                    continue
            # EXIT FROM GAME
            elif choice == "5":
                print("You left the game!")
                break
            else:
                print("Unknown choice")