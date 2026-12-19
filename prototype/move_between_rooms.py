"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.

# Set the starting room
current_room = "Great Hall"

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# Main gameplay loop
while current_room != "exit":
    # Display the current room.
    print(f"You are in the {current_room}")

    # Prompt for a movement command or "exit".
    command = input("Enter your move (go north, go east, go south, go west, or exit): ").strip()

    # Branch for a valid move, exit, or invalid input.
    # Check if player wants to exit.
    if command.lower() == "exit":
        current_room = "exit"
        print("Thanks for playing!")

    # Check if player entered a valid movement command.
    elif command.lower().startswith("go "):
        direction = command[3:].strip()

    # Update the room only after a valid movement command.
    if direction in rooms[current_room]:
        currrent_room = rooms[current_room][direction]
    else:
        print("You can't go that way!")

    # Handle unrecognized commands or typos.
else:
    print("Invalid command. Please enter "go [direction]" or "exit".")
          
    
    
