import rooms
import game


def move() -> None:
    direction = input("Where would you like to go?\n")
    if direction in game.current_room.connection_names:
        connection = game.current_room.connections[direction]
        if not connection.req_item or connection.req_item in game.player.inv:
            game.current_room.mark_as_explored()
            game.current_room = rooms.room_set[connection.next_room]
            game.current_room.print_entry_msg()
            if game.current_room.enemies:
                pass  # tu będzie kod odpowiadający za start walki
        else:
            connection.print_no_req_item_msg()
    else:
        print("\nInvalid direction!\n")


def attack() -> None:  # placeholder
    enemy = input("Which enemy would you like to attack?\n")
    print(f"ok u pwn'd {enemy}")


def look_around() -> None:
    game.current_room.print_description()


def pick_up() -> None:  # placeholder
    item = input("Which item would you like to pick up?\n")
    print(f"ok u picked up {item}")


def search() -> None:
    container_name = input("What would you like to search?\n")
    if container_name in game.current_room.container_names:
        container = game.current_room.containers[container_name]
        if container.contents:
            container.print_search_msg()
            for item in container.contents:
                game.player.add_to_inv(item)
            container.empty()
        else:
            print("\nYou find nothing useful.\n")
    else:
        print("\nInvalid target!\n")


def interact() -> None:
    interact_name = input("What would you like to interact with?\n")
    if interact_name in game.current_room.interactable_names:
        interaction = game.current_room.interactables[interact_name]
        if interaction.is_undepleted:
            interaction.print_interact_msg()
            game.player.add_to_inv(interaction.reward)
            interaction.use()
        else:
            interaction.print_depleted_msg()
    else:
        print("\nInvalid target!\n")


def use_item() -> None:  # placeholder
    item = input("Which item would you like to use?\n")
    print(f"ok u used {item}")


def show_inventory() -> None:
    if game.player.inv:
        print("\nYour items:")
        for item in game.player.inv:
            print(f"- {item.name}")
        print()
    else:
        print("\nYou don't have anything.\n")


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
    "use item": use_item,
    "inventory": show_inventory,
    "help": help,
}
