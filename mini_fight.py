import random
class Character:
    def __init__(self, nickname, hp, weapon):
        self.nickname = nickname
        self.hp = hp
        self.max_hp = hp
        self.weapon = weapon
    def take_damage(self, damage):
            self.hp -= damage
            if self.hp < 0:
                self.hp = 0
            print(f"{self.nickname} took {damage} damage. \nHP left: {self.hp}")
    def attack(self, enemy):
        damage = random.randint(self.weapon.min_damage, self.weapon.max_damage)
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
            print(f"{self.player.nickname} took all the goblins gold!")
        else:
            print(f"{self.enemy.nickname} killed the {self.player.nickname}!")
class Player(Character):
    def __init__(self, nickname, hp, weapon):
        super().__init__(nickname, hp, weapon)
        self.inventory = []
        self.gold = 100  
    def add_item(self, item):
        self.inventory.append(item)
    def heal(self):
        if len(self.inventory) > 0:
            potion = self.inventory.pop(0)
            self.hp += potion.heal_amount
            print(f"{self.nickname} used {potion.potion_name} and healed for {potion.heal_amount} HP!")
    def pay_items(self, item):
            self.gold -= item.price_potion
            self.add_item(item)
class Goblin(Character):
    def __init__(self, nickname, hp, weapon):
        super().__init__(nickname, hp, weapon)
        self.gold = 15
    def steal_gold(self, player):
        number = random.randint(1, 100)
        if number <= 25 and player.hp <= 30 and player.gold > 0:
            self.gold += min(5, player.gold)
            player.gold -= min(5, player.gold)
            print(f"{self.nickname} robbed gold from {player.nickname}")
    def attack(self, enemy):
        super().attack(enemy)
        self.steal_gold(enemy)
class Warrior(Player):
    def attack(self):
       pass
class Tank(Player):
    def take_damage(self, damage):
        damage = max(0, damage - 5)
        super().take_damage(damage)
# Weapon
sword = Weapon("Wooden sword", 10, 15)
axe = Weapon("Axe", 15, 20)
bat = Weapon("Wooden bat", 12, 17)
# Enemy
hero = Player("Niko", 50, axe)
hero_tank = Tank("Mr. Chest", 65, sword)
goblin_1 = Goblin("Goblin", 55, bat)
# Heal
heal_potion = Potion("Heal potion", 15)
# Fight
fight = Battle(hero, goblin_1)
# Menu
def main_menu(player):
    while True:
        print("\t\t\t\t--=Menu=--")
        print("\n1\t-\tPlay")
        print("2\t-\tShop")
        print("3\t-\tBase player stats")
        print("4\t-\tExit")
        choice = input("\nChoose: ")
        if choice == "1":
            print("Soon..")
        elif choice == "2":
            print("--=Shop=--")
            print(f"#-Heal potion-# \nPrice: {heal_potion.price_potion} coins \nAbility: The potion heal a player from 15 to 20 hp-points")
            while True:
                print("\n\n1\t-\tBuy the potion \n2\t-\tLeave to the menu")
                n_choice = input("\nChoose: ") 
                if n_choice == "1":
                    if player.gold < heal_potion.price_potion:
                        print(f"{player.nickname} doesn't have enough money for {heal_potion.potion_name}!")
                    else:
                        player.pay_items(Potion("Heal potion", 15))
                        print("You bought one heal potion")
                elif n_choice == "2":
                    break
        elif choice == "3":
            items_text = ", ".join(item.potion_name for item in player.inventory) or "Empty"
            print(f"\nName of player: {player.nickname} \nHp of player: {player.hp} \nWeapon of player: {player.weapon.weapon_name} \nInventory: {items_text} \nGold: {player.gold}")
        elif choice == "4":
            print("You left the game!")
            break
        else:
            print("Unknown choice") 
fight.start()
main_menu(hero)