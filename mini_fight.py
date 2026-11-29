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
        print(f"\n{self.nickname} attacks {enemy.nickname} with {self.weapon.weapon_name}!")
        enemy.take_damage(damage)
    def is_alive(self):
        return self.hp > 0
class Weapon:
    def __init__(self, weapon_name, min_damage, max_damage):
        self.weapon_name = weapon_name
        self.min_damage = min_damage
        self.max_damage = max_damage
class Potion:
    def __init__(self, potion_name, price_potion):
        self.potion_name = potion_name
        self.price_potion = price_potion
        self.heal_amount = random.randint(15, 20)
class Player(Character):
    def __init__(self, nickname, hp, max_hp, weapon):
        super().__init__(nickname, hp, max_hp, weapon)
        self.inventory = []
        self.gold = 100  
    def heal(self):
        if len(self.inventory) > 0:
            potion = self.inventory.pop(0)
            old_hp = self.hp
            self.hp += potion.heal_amount
            if self.hp > self.max_hp:
                self.hp = self.max_hp
            healed = self.hp - old_hp
            print(f"{self.nickname} used {potion.potion_name} and healed for {healed} HP!")
    def pay_items(self, item):
            self.gold -= item.price_potion
            self.inventory.append(item)
class Goblin(Character):
    def __init__(self, nickname, hp, max_hp, weapon):
        super().__init__(nickname, hp, max_hp, weapon)
        self.gold = 15
    def steal_gold(self, player):
        number = random.randint(1, 100)
        if number <= 25 and player.is_alive() and player.gold > 0 and player.hp > self.weapon.max_damage:
            stolen_gold = min(5, player.gold)
            self.gold += stolen_gold
            player.gold -= stolen_gold
            print(f"{self.nickname} robbed {stolen_gold} gold from {player.nickname}")
    def attack(self, enemy):
        super().attack(enemy)
        self.steal_gold(enemy)
class Warrior(Player):
    def __init__(self, nickname, hp, max_hp, weapon):
        super().__init__(nickname, hp, max_hp, weapon)
        self.bonus_damage = 5
class Tank(Player):
    def take_damage(self, damage):
        damage = max(0, damage - 5)
        super().take_damage(damage)
class Battle:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
    def start(self):
        while self.player.is_alive() and self.enemy.is_alive():
            self.player.attack(self.enemy)
            if self.enemy.is_alive():
                self.enemy.attack(self.player)
        if self.player.is_alive():
            self.player.gold += self.enemy.gold
            self.enemy.gold = 0
            print(f"{self.player.nickname} killed the {self.enemy.nickname}!")
            print(f"{self.player.nickname} took all the {self.enemy.nickname} gold!")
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
        self.enemies = [goblin_1, goblin_2, goblin_3]
        self.level = 1
    def beginn_fight(self):
        for enemy in self.enemies:
            fight = Battle(self.player, enemy)
            fight.start()
            if not self.player.is_alive():
                print(f"\n\t\t--=You dead from {enemy.nickname}")
                break
        if self.player.is_alive():
            print(f"{self.level} level cleared!")
            self.level += 1
        self.player.hp = self.player.max_hp
        for enemy in self.enemies:
            enemy.hp = enemy.max_hp
            enemy.gold = 15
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
                self.dungeon.beginn_fight()
            elif choice == "2":
                print("--=Shop=--")
                print(f"#-Heal potion-# \nPrice: {heal_potion.price_potion} coins \nAbility: The potion heal a player from 15 to 20 hp-points")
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
sword = Weapon("Wooden sword", 10, 15)
axe = Weapon("Axe", 15, 20)
bat = Weapon("Wooden bat", 12, 17)
# Hero
hero_warrior = Warrior("Niko", 50, 50, axe)
hero_tank = Warrior("Mr. Chest", 50, 50, sword)
def show_player_stats(nickname, hp, weapon):
        print("\nName of the player: ", nickname)
        print("Hp of the player: ", hp)
        print("Weapon of the player: ", weapon)
# Monster
goblin_1 = Goblin("Goblin", 55, 55, bat)
goblin_2 = Goblin("Goblin", 55, 55, bat)
goblin_3 = Goblin("Goblin", 55, 55, bat)
# Heal
heal_potion = Potion("Heal potion", 15)
# Menu
# Play
def heros(hero1, hero2):
    print("\n\t\t\t--=Heros=--")
    print(f"\n1.\t-={hero1}=-")
    show_player_stats(hero_warrior.nickname, hero_warrior.hp, hero_warrior.weapon.weapon_name)
    print(f"\n2.\t-={hero2}=-")
    show_player_stats(hero_tank.nickname, hero_tank.hp, hero_tank.weapon.weapon_name)
heros(hero_warrior.nickname, hero_tank.nickname)
choose_player = [hero_warrior, hero_tank]
choose_n = input("\nChoose your character: ")
while True:
    if choose_n == "1":
        choose_n = choose_player[0]
        break
    elif choose_n == "2":
        choose_n = choose_player[1]
        break
    else:
        print("Unknown choice")  
input("Press enter to start the game: ")  
menu = Menu(choose_n)
menu.run()
