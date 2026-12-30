import random


class Weapon:

    def __init__(self, name, min_damage, max_damage, critical_damage, crit_multiplier, price, description):
        self.name = name
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.critical_damage = critical_damage
        self.crit_multiplier = crit_multiplier
        self.price = price
        self.description = description

    def __str__(self):
        return f"\nWeapon:\t{self.name}\nPrice:\t{self.price}\nMin. damage:\t{self.min_damage}\nMax. damage:\t{self.max_damage}\nCrit. chance:\t{self.critical_damage}%{self.description}"

    def crit_damage(self, damage):
        number = random.randint(1, 100)
        is_crit = False
        if number <= self.critical_damage:
            damage *= self.crit_multiplier
            is_crit = True
        return int(damage), is_crit

    
class Armor:

    def __init__(self, name, protection, durability, max_durability, price, description):
        self.name = name
        self.protection = protection
        self.durability = durability
        self.max_durability = max_durability
        self.price = price
        self.description = description
        
    def __str__(self):
        return f"\nArmor:\t\t{self.name}\nPrice:\t\t{self.price}\nDurability:\t{self.durability}/{self.max_durability}{self.description}"

    def defence(self, damage):
        damage -= self.protection
        if damage < 0:
            damage = 0
            print("Attack completely neutralized")
        return (damage)
    
    def durability_check(self):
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

    def __str__(self):
        return f"\nPotion:\t{self.name}\nPrice:\t{self.price}{self.description}"