import random
class Character:
    def __init__(self, nickname, hp, max_hp, weapon):
        self.nickname = nickname
        self.hp = hp
        self.max_hp = max_hp
        self.weapon = weapon
        self.bonus_damage = 0
    def take_damage(self, damage):
            self.hp -= damage
            if self.hp < 0:
                self.hp = 0
            print(f"{self.nickname} took {damage} damage. \nHP left: {self.hp}")
    def attack(self, enemy):
        damage = random.randint(self.weapon.min_damage, self.weapon.max_damage) + self.bonus_damage
        damage, is_crit = self.weapon.crit_damage(damage)
        print(f"\n{self.nickname} attacks {enemy.nickname} with {self.weapon.weapon_name}!")
        if is_crit:
            print("Crit hit!")
        enemy.take_damage(damage)
    def is_alive(self): 
        return self.hp > 0
class Weapon:
    def __init__(self, weapon_name, min_damage, max_damage, critical_damage, crit_multiplier):
        self.weapon_name = weapon_name
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.critical_damage = critical_damage
        self.crit_multiplier = crit_multiplier
    def crit_damage(self, damage):
        number = random.randint(1, 100)
        is_crit = False
        if number <= self.critical_damage:
            damage *= self.crit_multiplier
            is_crit = True
        return int(damage), is_crit
class Potion:
    def __init__(self, potion_name, price_potion):
        self.potion_name = potion_name
        self.price_potion = price_potion
        self.heal_amount = random.randint(15, 20)
class Player(Character):
    def __init__(self, nickname, hp, max_hp, weapon, player_class):
        super().__init__(nickname, hp, max_hp, weapon)
        self.inventory = []
        self.gold = 100 
        self.player_class = player_class
    def heal(self):
        if len(self.inventory) > 0:
            potion = self.inventory.pop(0)
            old_hp = self.hp
            self.hp += potion.heal_amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp
            healed = self.hp - old_hp
            print(f"{self.nickname} used {potion.potion_name} and healed for {healed} HP!")
        else:
            print("You don't have any heal potions!")
    def pay_items(self, item):
            self.gold -= item.price_potion
            self.inventory.append(item)
class Goblin(Character):
    def __init__(self, nickname, hp, max_hp, weapon, level=1):
        super().__init__(nickname, hp, max_hp, weapon)
        multiplier = 1 + (level - 1) * 0.15
        self.hp = int(self.hp * multiplier)
        self.max_hp = int(self.max_hp * multiplier) 
        self.bonus_damage += int(weapon.min_damage * (level - 1) * 0.15)     
        self.gold = 20
        self.gold = int(self.gold * (level - 1) * 0.25)
    def steal_gold(self, player):
        number = random.randint(1, 100)
        if number <= 25 and player.is_alive() and player.gold > 0 and player.hp > self.weapon.max_damage:
            g_stolen_gold = min(7, player.gold)
            self.gold += g_stolen_gold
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
            number = random.randint(15, 25)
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
                break
        print(f"{self.player.nickname} killed all monster!")
        print(f"{self.level} level cleared!")
        self.level += 1
        self.player.hp = self.player.max_hp
        self.spawn_mobs()
class Menu:
    def __init__(self, player):
        self.player = player
        self.dungeon = Dungeon(self.player)
    def run(self):
        while True:
            print("\n\t\t\t\t--=Menu=--")
            print("\n1\t-\tPlay")
            print("2\t-\tShop")
            print("3\t-\tPlayer stats")
            print("4\t-\tExit")
            choice = input("\nChoose: ")
            if choice == "1":
                self.dungeon.begin_fight()
            elif choice == "2":
                print("--=Shop=--")
                print(f"#-Heal potion-# \nPrice: {heal_potion.price_potion} coins \nAbility: The potion heal a player from 15 to 20 HP points")
                while True:
                    print("\n\n1\t-\tBuy the potion \n2\t-\tLeave to the menu")
                    n_choice = input("\nChoose: ") 
                    if n_choice == "1":
                        if self.player.gold < heal_potion.price_potion:
                            print(f"{self.player.nickname} doesn't have enough money for {heal_potion.potion_name}!")
                        else:
                            self.player.pay_items(Potion("Heal potion", 15))
                            print("You bought one heal potion")
                    elif n_choice == "2":
                        break
            elif choice == "3":
                items_text = ", ".join(item.potion_name for item in self.player.inventory) or "Empty"
                print(f"\nName of player: {self.player.nickname} \nHp of player: {self.player.hp} \nWeapon of player: {self.player.weapon.weapon_name} \nInventory: {items_text} \nGold: {self.player.gold}")
            elif choice == "4":
                print("You left the game!")
                break
            else:
                print("Unknown choice")
# Weapon
sword = Weapon("Wooden sword", 15, 20, 15, 1.25)
axe = Weapon("Axe", 20, 25, 10, 1.5)
bat = Weapon("Wooden bat", 17, 22, 15, 1.25)
# Hero
hero_warrior = Warrior("Warrior", 100, 100, axe, "warrior")
hero_tank = Tank("Tank", 120, 120, sword, "tank")
# Heal
heal_potion = Potion("Heal potion", 15)
# Play
def show_player_stats(nickname, hp, weapon, player_class):
    print("\nName of the player: ", nickname)
    print("Hp of the player: ", hp)
    print("Weapon of the player: ", weapon)
    print("Class of the player: ", player_class)
def heros(hero1, hero2):
    print("\n\t\t\t--=Heros=--")
    print(f"\n1.\t-={hero1.nickname}=-")
    show_player_stats(hero1.nickname, hero1.hp, hero1.weapon.weapon_name, hero1.player_class)
    print(f"\n2.\t-={hero2.nickname}=-")
    show_player_stats(hero2.nickname, hero2.hp, hero2.weapon.weapon_name, hero2.player_class)
heros(hero_warrior, hero_tank)
choose_player = [hero_warrior, hero_tank]
while True:
    choose_n = input("\nChoose your character: ")
    if choose_n == "1":
        choose_n = choose_player[0]
        choose_n.nickname = input("Enter your nickname: ")
        break
    elif choose_n == "2":
        choose_n = choose_player[1]
        choose_n.nickname = input("Enter your nickname: ")
        break
    else:
        print("Unknown choice")
# Menu 
input("Press enter to start the game: ")  
menu = Menu(choose_n)
menu.run()