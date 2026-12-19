import random
from items import Weapon, Armor, Potion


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
            print(f"{self.nickname} took {damage} damage. \nHP left: {self.hp}/{self.max_hp}")

    def attack(self, enemy):
        damage = random.randint(self.weapon.min_damage, self.weapon.max_damage) + self.bonus_damage
        damage, is_crit = self.weapon.crit_damage(damage)
        print(f"\n{self.nickname} attacks {enemy.nickname} with {self.weapon.name}!")
        if is_crit:
            print("Crit hit!")
        enemy.take_damage(damage)

    def is_alive(self): 
        return self.hp > 0

    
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
        self.gold = 15
        self.gold += int(self.gold * (level - 1) * 0.10)

    def steal_gold(self, player):
        number = random.randint(1, 100)
        if number <= 25 and player.is_alive() and player.gold > 0 and player.hp > self.weapon.max_damage:
            g_stolen_gold = min(5, player.gold)
            player.gold -= g_stolen_gold
            print(f"{self.nickname} robbed {g_stolen_gold} gold from {player.nickname}")

    def attack(self, enemy):
        super().attack(enemy)
        self.steal_gold(enemy)