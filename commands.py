import rooms
import game


def move() -> None:
    current_room = rooms.room_set[game.current_room_name]
    direction = input("Where would you like to go?\n")
    if direction in current_room.connection_names:
        connection = current_room.connections[direction]
        if not connection.req_item or connection.req_item in game.player.inv:
            current_room.mark_as_explored()
            game.current_room_name = connection.next_room
            current_room = rooms.room_set[game.current_room_name]
            if current_room.is_explored:
                print(current_room.returnal)
            else:
                print(current_room.introduction)
            if current_room.has_enemies:
                pass  # tu będzie kod odpowiadający za start walki
        else:
            print(connection.no_req_item_msg)
    else:
        print("Invalid direction!\n")


def attack() -> None:  # placeholder
    enemy = input("Which enemy would you like to attack?\n")
    print(f"ok u pwn'd {enemy}")


def look_around() -> None:
    print(rooms.room_set[game.current_room_name].description)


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
