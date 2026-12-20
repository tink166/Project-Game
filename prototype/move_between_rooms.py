"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the starting room.
current_room = "Great Hall"

# Keep playing until the player enters "exit".
while True:
    print(f"You are in the {current_room}")
    command = input(
        "Enter your move (go north, go east, go south, go west, or exit): "
    ).strip().lower()

    if command == "exit":
        print("Thanks for playing!")
        break
    elif command.startswith("go "):
        direction = command[3:].strip()
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You can't go that way!")
    else:
        print('Invalid command. Please enter "go [direction]" or "exit".')
