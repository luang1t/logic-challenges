import sqlite3


'''
Challenge 1: The RPG Inventory Manager

Concepts: Nested Dictionaries, List Manipulation, Conditional Logic.

Task: Create a loot system for a hero's inventory.

1- Define an inventory dictionary where keys are item names and values are sub-dictionaries (e.g., {"weight": 1.5, "rarity": "rare", "quantity": 1}).

2- Write a function add_loot(inventory, new_item) that:

    - Adds the item to the inventory.

    - If the item already exists, increment the quantity key.

    - Constraint: The function must prevent adding an item if the total weight of the inventory exceeds 50kg.

3- Display the final inventory and the current total weight.
'''

def add_loot(inventory, new_item):
    name = new_item["name"]

    #Constraint for know if the weight is full or not
    current_weight = sum(item["weight"] * item["quantity"] for item in inventory.values())

    #To know the weight of the new item multiply de weight with the quantity
    new_item_weight = new_item["weight"] * new_item["quantity"]

    #Conditional to know if the inventory is full or not
    if current_weight + new_item_weight > 50:
        print(f"Cannot add {name}. Inventory too heavy! ({current_weight} + {new_item_weight}kg)\n")
        return

    #Conditional to know if the name of item already add in the inventory
    if name in inventory:
        
        #If yes just add a new quantity in the current quantity
        inventory[name]["quantity"] += new_item["quantity"]
        print(f"{new_item['quantity']} add in the {name} totaling {inventory[name]['quantity']} items\n")

    else:

        #If no just add a new item in the invetory
        inventory[name] = {

        "weight": new_item["weight"],
        "rarity": new_item["rarity"],
        "quantity": new_item["quantity"]

        }
            
        print(f"{name} added to inventory!\n")


my_inventory = {}


loots = [
    {"name": "Iron Sword", "weight": 5.0, "rarity": "Common", "quantity": 1},
    {"name": "Health Potion", "weight": 0.5, "rarity": "Common", "quantity": 5},
    {"name": "Steel Armor", "weight": 25.0, "rarity": "Uncommon", "quantity": 1},
    {"name": "Golden Statue", "weight": 15.0, "rarity": "Rare", "quantity": 1},
    {"name": "Health Potion", "weight": 0.5, "rarity": "Common", "quantity": 3}, # Just add the quanity
    {"name": "Dragon Egg", "weight": 20.0, "rarity": "Legendary", "quantity": 1}  # Will fail because the invetory is full
]

for loot in loots:
    add_loot(my_inventory,loot)

for key, value in my_inventory.items():
    
    print(f"{key:<18} | Qty: {value['quantity']:<3} | Weight: {value['weight']:>5.1f}kg | Rarity: {value['rarity']}")