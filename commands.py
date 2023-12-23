import rooms
import game
from classes import Weapon, Armour, HealingItem


def move_to_next_room(connection) -> None:
    game.current_room.mark_as_explored()
    game.current_room = rooms.room_set[connection.next_room]
    print(game.current_room.entry_msg)
    if game.current_room.enemies:
        pass  # tu będzie kod odpowiadający za start walki


def move() -> None:
    direction = input("Where would you like to go?\n")
    if direction in game.current_room.connection_names:
        connection = game.current_room.connections[direction]
        key_item_name = connection.req_item_name
        if key_item_name:
            if key_item_name in game.player.inv_item_names:
                connection.open()
                item_index = game.player.inv_item_names.index(key_item_name)
                item = game.player.inv[item_index]
                item.use()
                print(f"(Used the {key_item_name}.)")
                if item.is_depleted:
                    print("(No more uses left.)")
                    game.player.inv.remove(item)
                else:
                    print(f"(Remaining uses: {item.n_uses})")
                move_to_next_room(connection)
            else:
                print(connection.no_req_item_msg)
        else:
            move_to_next_room(connection)
    else:
        print("\nInvalid direction!\n")


# def move() -> None:
#     direction = input("Where would you like to go?\n")
#     if direction in game.current_room.connection_names:
#         connection = game.current_room.connections[direction]
#         if not connection.req_item or connection.req_item in game.player.inv:
#             if connection.req_item:
#                 pass
#             game.current_room.mark_as_explored()
#             game.current_room = rooms.room_set[connection.next_room]
#             print(game.current_room.entry_msg)
#             if game.current_room.enemies:
#                 pass  # tu będzie kod odpowiadający za start walki
#         else:
#             print(connection.no_req_item_msg)
#     else:
#         print("\nInvalid direction!\n")


def attack() -> None:  # placeholder
    enemy = input("Which enemy would you like to attack?\n")
    print(f"ok u pwn'd {enemy}")


def look_around() -> None:
    print(game.current_room.total_decription)


def pick_up() -> None:  # placeholder
    item_name = input("Which item would you like to pick up?\n")
    if item_name in game.current_room.item_names:
        item = game.current_room.items[item_name]
        game.player.add_to_inv(item)
        game.current_room.items.pop(item_name)
        print(f"\nYou picked up the {item_name}!\n")
    else:
        print("\nThere is no such item!\n")


def search() -> None:
    container_name = input("What would you like to search?\n")
    if container_name in game.current_room.container_names:
        container = game.current_room.containers[container_name]
        if container.contents:
            print(container.search_msg)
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
        if interaction.is_allowed:
            print(interaction.interact_msg)
            game.player.add_to_inv(interaction.reward)
            interaction.use()
        else:
            print(interaction.depleted_msg)
    else:
        print("\nInvalid target!\n")


def use_item() -> None:  # placeholder
    if game.player.inv:
        item_name = input("Which item would you like to use?\n")
        if item_name in game.player.inv_item_names:
            item_index = game.player.inv_item_names.index(item_name)
            item = game.player.inv[item_index]
            if isinstance(item, HealingItem):
                prev_hp = game.player.hp
                game.player.heal(item.heal_val)
                hp_diff = game.player.hp - prev_hp
                print(f"\nUsing the {item.name}, you regained {hp_diff} HP!")
                item.use()
                if item.is_depleted:
                    print("No more uses left.\n")
                    game.player.inv.remove(item)
                else:
                    print(f"Remaining uses: {item.n_uses}\n")
            else:
                print("\nYou cannot use that item!\n")
        else:
            print("\nYou don't own the chosen item!\n")
    else:
        print("\nYou don't own anything!\n")


def show_inventory() -> None:
    if game.player.inv:
        print("\nYour items:")
        i = 0
        for item in game.player.inv:
            if item.name[0] != "_":
                if i in {game.player.weapon_index, game.player.armour_index}:
                    print(item.inv_name + " [Equipped]")
                else:
                    print(item.inv_name)
            i += 1
        print()
    else:
        print("\nYou don't have anything.\n")


def equip() -> None:
    if game.player.inv:
        item_name = input("Which item would you like to equip?\n")
        if item_name in game.player.inv_item_names:
            item_index = game.player.inv_item_names.index(item_name)
            item = game.player.inv[item_index]
            match item:
                case Weapon():
                    game.player.weapon_index = item_index
                    print(f"\nYou equipped the {item.name} as a weapon!\n")
                case Armour():
                    game.player.armour_index = item_index
                    print(f"\nYou equipped the {item.name} as armour!\n")
                case _:
                    print("\nThe chosen item is not equippable!\n")
        else:
            print("\nYou don't have the chosen item!\n")
    else:
        print("\nYou don't have anything!\n")


def unequip_weapon() -> None:
    game.player.weapon_index = None
    print("\nYou unequipped your weapon!\n")


def unequip_armour() -> None:
    game.player.armour_index = None
    print("\nYou unequipped your armour!\n")


def unequip() -> None:
    has_weapon = game.player.weapon_index is not None
    has_armour = game.player.armour_index is not None
    match (has_weapon, has_armour):
        case (False, False):
            print("\nYou don't have anything equipped!\n")
        case (True, False):
            unequip_weapon()
        case (False, True):
            unequip_armour()
        case (True, True):
            match input("Unequip weapon or armour?\n"):
                case "weapon":
                    unequip_weapon()
                case "armour":
                    unequip_armour()
                case _:
                    print("\nInvalid input!\n")


def help() -> None:
    print("\nCommand list:")
    for command in command_set:
        print(command)
    print("exit\n")


command_set = {
    "look around": look_around,
    "pick up": pick_up,
    "search": search,
    "interact": interact,
    "inventory": show_inventory,
    "equip": equip,
    "unequip": unequip,
    "move": move,
    "attack": attack,
    "use": use_item,
    "help": help,
}
