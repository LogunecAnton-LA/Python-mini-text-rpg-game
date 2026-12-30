# Python Mini Text RPG

A console turn-based RPG written in Python using Object-Oriented Programming.

## Features

* **Combat System:** Turn-based battles with critical strikes, dodge chances, and turn-based status effects (burn damage).
* **Enemies:** Scaling enemies including Goblins (gold steal mechanic), Wolves, and a final Demon boss.
* **Equipment & Inventory:** Weapons, healing potions, and armor with durability that absorbs damage until broken.
* **Progression:** Multi-level dungeon exploration, an in-game shop, and campfire healing when health drops below 50%.
* **Standard Library Only:** Built with pure Python (`random`, `time`) without third-party dependencies.

## Project Structure

```text
Python-mini-text-rpg-game/
├── main.py          # Entry point and game initialization
├── characters.py    # Base Character, Player, and Enemy classes
├── items.py         # Weapon, Armor, and Potion classes
├── world.py         # Battle system, Dungeon, Shop, and Campfire logic
└── .gitignore       # Ignored files and cache
```

## Requirements & Usage

1. Install **Python 3.8** or higher.
2. Clone the repository:
   ```bash
   git clone https://github.com/LogunecAnton-LA/Python-mini-text-rpg-game.git
   cd Python-mini-text-rpg-game
   ```
3. Run the application:
   ```bash
   python main.py
   ```
