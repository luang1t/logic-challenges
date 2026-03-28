'''
Challenge 3: The Dungeon Navigator

Concepts: Coordinate Systems (x, y), Tuples as Dictionary Keys, Input Handling, Boundary Validation.

The Scenario
You are a hero exploring a 3x3 dungeon. The map is represented by a Coordinate System, where each room is a tuple (x, y). 
You need to create a navigation system that allows the player to move between rooms without "falling off" the map.

The Task
1 - Define the Map: Create a dictionary named dungeon_map where:

    - Keys: Tuples representing coordinates from (0, 0) to (2, 2).

    - Values: A string describing the room (e.g., "The Entrance", "Hidden Library", "Boss Chamber").

    - Make sure you have 9 rooms total (a 3x3 grid).

2 - Initial State: The player starts at current_pos = (0, 0).

3 - The Game Loop: Create a while True loop that:

    - Prints the description of the player's current room.

    - Asks for a movement command: w (up), s (down), a (left), or d (right).

4 - Movement Logic: * Up (w): Decreases y by 1.

    - Down (s): Increases y by 1.

    - Left (a): Decreases x by 1.

    - Right (d): Increases x by 1.

5 - Boundary Validation:

    - Before updating current_pos, calculate the new_pos.

    - Check if new_pos exists in dungeon_map.

    - If it exists: Update current_pos = new_pos.

    - If it doesn't: Print "You hit a solid stone wall!" and stay in the same room.

6 - Exit: Add a command (like quit) to break the loop.





'''

dungeon_map = {
    (0,0):"The Entrance",     (0,1):"Hidden Library",     (0,2):"Boss Chamber",
    (1,0):"Healing Station",  (1,1):"Training Room",      (1,2):"House of the Dragons",
    (2,0):"The Abism",        (2,1):"The blacksmith",     (2,2):"Final Boss"
}

#Initial the current position
current_pos = (0, 0)

print(f"Welcome, adventurer! You are at: {dungeon_map[current_pos]}")

while True:
    comand = input("\n(W/A/S/D) or (E)xit: ").upper()

    #Avoid if the user press enter or nothing in the terminal
    if not comand: continue
    comand = comand[0]

    if comand == 'E': break

    #Unpack the current pos using x,y like the position
    x, y = current_pos

    if comand == 'W': y -= 1
    elif comand == 'S': y += 1
    elif comand == 'A': x -= 1
    elif comand == 'D': x += 1
    else:
        print("Invalid command!")
        continue
    
    #Take the x and y end pass in a new position
    new_pos = (x,y)

    #Validate the position using in for see if the new_pos present in dungeon_map if yes the current_pos change.
    if new_pos in dungeon_map:
        current_pos = new_pos
        print(f"You moved to: {dungeon_map[current_pos]}")
    else:
        print(f"You hit a solid stone wall! Still at: {dungeon_map[current_pos]}")

print("Thanks for playing!")        