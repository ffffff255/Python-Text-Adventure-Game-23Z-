def move() -> None:
    import game
    import rooms

    direction = input("Where would you like to go?\n")
    if direction in rooms.room_set:
        current_room = rooms.room_set[game.current_room_name]
        current_room.mark_as_explored()
        game.current_room_name = direction
        current_room = rooms.room_set[game.current_room_name]
        if current_room.is_explored():
            print(current_room.returnal())
        else:
            print(current_room.introduction())
        if current_room.has_enemies():
            pass  # tu będzie kod odpowiadający za start walki
    else:
        print("This location does not exist!\n")


def attack() -> None:  # placeholder
    enemy = input("Which enemy would you like to attack?\n")
    print(f"ok u pwn'd {enemy}")


def look_around() -> None:
    from game import current_room_name
    from rooms import room_set

    print(room_set[current_room_name].description())


def pick_up() -> None:  # placeholder
    item = input("Which item would you like to pick up?\n")
    print(f"ok u picked up {item}")


def search() -> None:  # placeholder
    thing = input("What would you like to search?\n")
    print(f"ok u searched {thing}")


def interact() -> None:  # placeholder
    thing = input("What would you like to interact with?\n")
    print(f"ok u interacted with {thing}")


def help() -> None:
    print("\nCommand list:")
    for command in command_set:
        print(command)
    print("exit the game\n")


command_set = {
    "move": move,
    "attack": attack,
    "look around": look_around,
    "pick up": pick_up,
    "search": search,
    "interact": interact,
    "help": help,
}
