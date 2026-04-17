from rooms import room_handler

game_state = {
    "current_room": "entrance",
    "inventory": [],
    "choices": {},
    "game_over": False
}

def game_loop():
    print("Welcome to the Dungeon Game!\n")

    while not game_state["game_over"]:
        room_handler(game_state)

if __name__ == "__main__":
    game_loop()

