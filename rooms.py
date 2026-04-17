def room_handler(state):
    room = state["current_room"]

    if room == "entrance":
        entrance(state)
    elif room == "treasure":
        treasure_room(state)
    elif room == "boss":
        boss_room(state)

def entrance(state):
    print("\nYou are at the dungeon entrance.")
    print("You see a torch.")

    choice = input("Pick up torch? (yes/no): ").lower()

    if choice == "yes":
        state["inventory"].append("torch")
        print("You picked up the torch.")

    state["current_room"] = "treasure"

def treasure_room(state):
    print("\nYou enter a treasure room.")
    print("There is a sword here.")

    choice = input("Take sword? (yes/no): ").lower()

    if choice == "yes":
        state["inventory"].append("sword")
        print("You took the sword.")

    state["current_room"] = "boss"

def boss_room(state):
    print("\nA monster appears!")

    if "sword" in state["inventory"]:
        print("You have a sword.")
        choice = input("Fight or run? ").lower()

        if choice == "fight":
            print("You defeated the monster! You win!")
        else:
            print("You ran away. Game over.")
    else:
        print("You have no weapon. You lose!")

    state["game_over"] = True