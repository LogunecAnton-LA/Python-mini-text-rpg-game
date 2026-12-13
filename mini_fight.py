import random
class Character:
    def __init__(self, nickname, hp, max_hp, weapon):
        self.nickname = nickname
        self.hp = hp
        self.max_hp = max_hp
        self.weapon = weapon
        self.bonus_damage = 0
        self.armor = None
    def take_damage(self, damage):
            if self.armor:
                if self.armor.drbility():
                    damage = self.armor.defence(damage)
                else:
                    self.armor = None
                    print("Armor completely broken")
            self.hp -= damage
            if self.hp < 0:
                self.hp = 0
            print(f"{self.nickname} took {damage} damage. \nHP left: {self.hp}")
    def attack(self, enemy):
        damage = random.randint(self.weapon.min_damage, self.weapon.max_damage) + self.bonus_damage
        damage, is_crit = self.weapon.crit_damage(damage)
        print(f"\n{self.nickname} attacks {enemy.nickname} with {self.weapon.name}!")
        if is_crit:
            print("Crit hit!")
        enemy.take_damage(damage)
    def is_alive(self): 
        return self.hp > 0
class Weapon:
    def __init__(self, name, min_damage, max_damage, critical_damage, crit_multiplier, price, description):
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.critical_damage = critical_damage
        self.crit_multiplier = crit_multiplier
        self.price = price
        self.description = description
    def crit_damage(self, damage):
        number = random.randint(1, 100)
        is_crit = False
        if number <= self.critical_damage:
            damage *= self.crit_multiplier
            is_crit = True
        return int(damage), is_crit
class Armor:
    def __init__(self, name, protection, durability, price, description):
        self.name = name
        self.protection = protection
        self.durability = durability
        self.price = price
        self.description = description
    def defence(self, damage):
        damage -= self.protection
        if damage < 0:
            damage = 0
            print("Attack completely neutralized")
        return (damage)
    def drbility(self):
        self.durability -= min(random.randint(1, 2), self.durability)
        if self.durability <= 0:
            self.durability = 0
            return False
        else:
            return True
class Potion:
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description
        self.heal_amount = random.randint(15, 20)
class Player(Character):
    def __init__(self, nickname, hp, max_hp, weapon, player_class):
        super().__init__(nickname, hp, max_hp, weapon)
        self.inventory = []
        self.gold = 15 
        self.player_class = player_class
    def heal(self):
        if len(self.inventory) > 0:
            potion = self.inventory.pop(0)
            old_hp = self.hp
            self.hp += potion.heal_amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp
            healed = self.hp - old_hp
            print(f"{self.nickname} used {potion.name} and healed for {healed} HP!")
        else:
            print("You don't have any heal potions!")
    def buy_items(self, item):
            self.gold -= item.price
            if isinstance(item, Potion):
                self.inventory.append(item)
            elif isinstance(item, Armor):
                self.armor = item
            elif isinstance(item, Weapon):
                self.weapon = item
            else:
                print("Unknown item")
class Goblin(Character):
    def __init__(self, nickname, hp, max_hp, weapon, level=1):
        super().__init__(nickname, hp, max_hp, weapon)
        multiplier = 1 + (level - 1) * 0.15
        self.hp = int(self.hp * multiplier)
        self.max_hp = int(self.max_hp * multiplier) 
        self.bonus_damage += int(weapon.min_damage * (level - 1) * 0.15)     
        self.gold = 10
        self.gold += int(self.gold * (level - 1) * 0.25)
    def steal_gold(self, player):
        number = random.randint(1, 100)
        if number <= 25 and player.is_alive() and player.gold > 0 and player.hp > self.weapon.max_damage:
            g_stolen_gold = min(7, player.gold)
            player.gold -= g_stolen_gold
            print(f"{self.nickname} robbed {g_stolen_gold} gold from {player.nickname}")
    def attack(self, enemy):
        super().attack(enemy)
        self.steal_gold(enemy)
class Warrior(Player):
    def __init__(self, nickname, hp, max_hp, weapon, player_class):
        super().__init__(nickname, hp, max_hp, weapon, player_class)
        self.bonus_damage = 5
class Tank(Player):
    def take_damage(self, damage):
        blocked = min(5, damage)
        damage -= blocked
        print(f"Blocked {blocked} damage")
        super().take_damage(damage)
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
            number = random.randint(20, 25)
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
        self.enemies = [
            Goblin("goblin", 65, 65, bat, level=self.level),
            Goblin("goblin", 65, 65, bat, level=self.level),
            Goblin("goblin", 65, 65, bat, level=self.level)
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
                "Heal Potion": [Potion("heal potion", 15, "\nAbility:\tThe potion heal a player from 15 to 20 HP points"), Potion("heal potion", 15, "\nAbility:\tThe potion heal a player from 15 to 20 HP points")],
        }       
    def restock_armors(self):
        self.armors = {
            "Iron Chestplate": [Armor("iron chestplate", 5, 75, 200, "\nAbility:\tThe armor reduces incoming damage by 5")],
        }
    def restock_weapons(self):
        self.weapons = {
            "Knife": [Weapon("knife", 8, 10, 5, 1.05, 15, "\nAbility:\tNone")],
            "Dagger": [Weapon("dagger", 12, 15, 7, 1.10, 100, "\nAbility:\tNone")],
        }
    def buy_items(self):
        print("\n\t\t--=Shop=--")
        while True:
            shop_menu = {
               f"\n{1}": "Potion=-",
                    2: "Armor=-",
                    3: "Weapon=-",
                    4: "Leave from shop=-"
            } 
            for number, name in shop_menu.items():
                print(f"{number}\t-\t{name}")
            category = input("\nChoose a category: ")
            # POTION
            if category == "1":
                names = list(self.potions.keys())
                print("\n")
                for idx, name in enumerate(names, start=1): 
                    print(f"{idx}\t-\t--={name}=--")
                indetify = input("\nIndetify the potion (input number): ")
                if indetify == "1":
                    potion_shelf = self.potions["Heal Potion"]
                elif indetify == "2":
                # NEW POTION
                    print("Soon...")
                    continue
                else:
                    print("Unknown choice")
                    continue
                category = potion_shelf
            # ARMOR
            elif category == "2":
                names = list(self.armors.keys())
                print("\n")
                for idx, name in enumerate(names, start=1): 
                    print(f"{idx}\t-\t--={name}=--")
                indetify = input("\nIndetify the armor (input number): ")
                if indetify == "1":
                    armor_shelf = self.armors["Iron Chestplate"]
                elif indetify == "2":
                # NEW ARMOR
                    print("Soon...")
                    continue
                else:
                    print("Unknown choice")
                    continue
                category = armor_shelf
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
                print(f"\nName of item: {category[0].name}\nPrice: {category[0].price}{category[0].description}")
                while True:
                    print("\nItem count:\t", len(category))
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
        while True:
            print("\n\t\t\t\t--=Menu=--")
            print("\n1\t-\tPlay")
            print("2\t-\tShop")
            print("3\t-\tPlayer stats")
            print("4\t-\tExit")
            choice = input("\nChoose: ")
            # PLAY DUNGEON
            if choice == "1":
                if self.player.hp < int(self.player.max_hp * 0.5):
                    print("You need more hp!")
                    continue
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
                print(f"\nName of player: {self.player.nickname} \nHp of player: {self.player.hp} \nWeapon of player: {self.player.weapon.name} \nInventory: {potion_text} \nGold: {self.player.gold} \nArmor: {armor_text}")
                # EXIT FROM GAME
            elif choice == "4":
                print("You left the game!")
                break
            else:
                print("Unknown choice")
# WEAPONS
bat = Weapon("Wooden Bat", 17, 22, 15, 1.25, 0, "Ability: None")
fists = Weapon("Fists", 3, 7, 5, 1.15, 0, "Ability: None")
# HERO
hero = Player("", 100, 100, fists, "Monster Hunter")
# PLAYER NAME
forbiddenNames = ["admin", "system", "bot", "player", "user", "error", "null", "boss", "monster", "demon", "king", "god", "game", "rpg", "quest", "level", "npc", "cheater"]
while True:
    hero_name = input("Enter your nickname: ").strip()
    if len(hero_name) < 3 or len(hero_name) > 12:
        print("Error: Nickname is too short or too long")
        continue
    if not hero_name.isalnum():
        print("Error: Only letters and numbers are allowed")
        continue
    if hero_name.lower() in forbiddenNames:
        print("Error: This name is forbidden")
        continue
    else:
        hero.nickname = hero_name
        break
# MENU  
input("Press enter to start the game: ")  
menu = Menu(hero)
menu.run()