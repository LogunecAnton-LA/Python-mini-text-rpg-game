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
        self.burn_turns = 0
        self.burn_damage = 0

    def take_damage(self, damage):
            
            if self.armor:
                damage = self.armor.defence(damage)

                if not self.armor.durability_check():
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

    def __init__(self, nickname, hp, max_hp, weapon):
        super().__init__(nickname, hp, max_hp, weapon)
        self.inventory = []
        self.gold = 15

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

    def process_effects(self):

        if self.burn_turns > 0:
            self.burn_turns -= 1
            self.hp -= self.burn_damage
            if self.hp < 0:
                self.hp = 0
            print(f"Fire damage! (-{self.burn_damage} HP)")

            if self.burn_turns == 0:
                print("Fire effect is gone!")  
             


class Enemy(Character):
    
    def __init__(self, nickname, hp, max_hp, weapon, gold=0, level=1):
        super().__init__(nickname, hp, max_hp, weapon)
        multiplier = 1 + (level - 1) * 0.15
        self.hp = int(self.hp * multiplier)
        self.max_hp = int(self.max_hp * multiplier) 
        self.bonus_damage += int(weapon.min_damage * (level - 1) * 0.15)
        self.gold = int(gold * ( 1 + (level - 1) * 0.10))


class Goblin(Enemy):

    def __init__(self, nickname, hp, max_hp, weapon, level=1):
        super().__init__(nickname, hp, max_hp, weapon, gold=15, level=level)

    def steal_gold(self, enemy):

        number = random.randint(1, 100)

        if number <= 25 and enemy.is_alive() and enemy.gold > 0 and enemy.hp > self.weapon.max_damage:
            g_stolen_gold = min(5, enemy.gold)
            enemy.gold -= g_stolen_gold
            print(f"{self.nickname} robbed {g_stolen_gold} gold from {enemy.nickname}")

    def attack(self, enemy):
        super().attack(enemy)
        self.steal_gold(enemy)


class Wolf(Enemy):

    def __init__(self, nickname, hp, max_hp, weapon, level=1):
        super().__init__(nickname, hp, max_hp, weapon, gold=25, level=level)

    def _try_dodge(self):

        if random.randint(1, 100) <= 15:
            print(f"{self.nickname} dodged the attack!")
            return True
        return False
    
    def take_damage(self, damage):

        if self._try_dodge():
            return
        super().take_damage(damage)


class Boss(Character):

    def __init__(self, nickname, hp, max_hp, weapon):
        super().__init__(nickname, hp, max_hp, weapon)
        self.gold = 250

    def fire_attack(self, enemy):
        
        if random.randint(1, 100) <= 20:
            print(f"{self.nickname} used its ability: --=Fire Fists=--")
            enemy.burn_turns = random.randint(2, 5)
            enemy.burn_damage = random.randint(3, 7)
            
    def attack(self, enemy):
        super().attack(enemy)
        self.fire_attack(enemy)



