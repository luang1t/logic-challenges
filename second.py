'''
Challenge 2: Turn-Based Initiative System

Concepts: Tuples, Sorting with Lambda, Tie-breaking Logic.

The Scenario
In a tabletop RPG, "Initiative" determines the order in which characters take their turns during combat. You need to build a system that calculates the total initiative and ranks the players.

The Task
1 - Input: You will receive a list of tuples. Each tuple represents a combatant in the format:

    (name, base_agility, d20_bonus_roll)

2 - Calculation: The Total Initiative Score is the sum of base_agility + d20_bonus_roll.

3 - The Sorting Rules (Priority):

    Rule 1: The character with the highest Total Initiative Score goes first.

    Rule 2 (The Tie-breaker): If two or more characters have the same Total Score, the one with the highest Base Agility takes priority.

4 - Final Output: * Display a formatted ranking table showing the turn order.

    The table should include: Position, Name, Total Score, and Base Agility.
'''

total_initiative_score = lambda tupla: (tupla[1] + tupla[2], tupla[1])
#Creates a sorting key (tuple) containing: (Total Score, Base Agility) for tie-breaking.

combatants = [
    ("Arthur", 10, 5),    # Total: 15, Agility: 10
    ("Morgana", 12, 3),   # Total: 15, Agility: 12 (Should be ahead of Arthur)
    ("Galahad", 8, 2),    # Total: 10, Agility: 8
    ("Vivian", 12, 10),   # Total: 22, Agility: 12
    ("Lancelot", 15, 0)   # Total: 15, Agility: 15 (Should be first in the 15-point tie)
]

sorted_combatants = sorted(combatants,key=total_initiative_score,reverse=True)
#Sorts combatants in descending order using the tie-breaker logic.

for indice, item in enumerate(sorted_combatants):
    print(f"{indice + 1}º {item[0]} - Total Score {item[2]+item[1]}, Base Agility {item[1]}")
