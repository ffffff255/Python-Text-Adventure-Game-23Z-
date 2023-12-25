"""Functions used to execute player commands."""
import rooms
import config
from classes import Weapon, Armour, HealingItem


def wrong_command() -> None:
    print(
        "\nThis command does not exist, type 'help' for the list of commands\n"
    )


def exit_the_game() -> None:
    config.game_on = False


def help() -> None:
    print("\nCommand list:")
    for command in COMMANDS:
        print(command)
    print()


def combat_help() -> None:
    print("\nCombat command list:")
    for command in COMBAT_COMMANDS:
        print(command)
    print()


def combat() -> None:
    print("\nYou entered combat!")
    round_i = 1
    while config.player.is_alive and config.current_room.enemies:
        print(f"ROUND {round_i}")
        print(f"Your health: {config.player.hp}/{config.player.max_hp}HP")
        if config.player.has_weapon:
            weapon_str = f"Your weapon: {config.player.weapon.name} "
        else:
            weapon_str = "You are unarmed. "
        atk_str = f"({config.player.atk} ATK)"
        print(weapon_str + atk_str)
        if config.player.has_armour:
            armour_str = f"Your armour: {config.player.armour.name} "
        else:
            armour_str = "You are unarmoured. "
        def_str = f"({config.player.defence} DEF)"
        print(armour_str + def_str)
        print()
        player_turn = True
        while player_turn:
            player_command = input("Your turn, what do you do?\n")
            COMBAT_COMMANDS.get(player_command, wrong_command)()
            if not config.game_on:
                return
            if player_command in {"attack", "use"}:
                player_turn = False
        for enemy in config.current_room.enemies.values():
            print(f"The {enemy.name} attacks!")
            config.player.take_dmg(enemy.atk)
        print()
        round_i += 1
    if not config.current_room.enemies:
        print("You won!")


def move_to_next_room(connection) -> None:
    config.current_room.mark_as_explored()
    config.current_room = rooms.room_set[connection.next_room_name]
    print(config.current_room.entry_msg)
    if config.current_room.enemies:
        combat()


def move() -> None:
    direction = input("Where would you like to go?\n")
    if direction in config.current_room.connection_names:
        connection = config.current_room.connections[direction]
        key_item_name = connection.req_item_name
        if key_item_name:
            if key_item_name in config.player.inv_item_names:
                connection.open()
                item_index = config.player.inv_item_names.index(key_item_name)
                item = config.player.inv[item_index]
                item.use()
                print(f"(Used the {key_item_name}.)")
                if item.is_depleted:
                    print("(No more uses left.)")
                    config.player.remove_from_inv(item)
                else:
                    print(f"(Remaining uses: {item.n_uses})")
                move_to_next_room(connection)
            else:
                print(connection.no_req_item_msg)
        else:
            move_to_next_room(connection)
    else:
        print("\nInvalid direction!\n")


def attack() -> None:
    if len(config.current_room.enemies) == 1:
        enemy_name = config.current_room.enemy_names[0]
    else:
        enemy_name = input("Which enemy would you like to attack?\n")
        while enemy_name not in config.current_room.enemy_names:
            print("Invalid enemy name!")
            enemy_name = input("Which enemy would you like to attack?\n")
    enemy = config.current_room.enemies[enemy_name]
    enemy.take_dmg(config.player.atk)
    if enemy.is_dead:
        config.current_room.enemies.pop(enemy_name)


def look_around() -> None:
    print(config.current_room.total_decription)


def pick_up() -> None:
    item_name = input("Which item would you like to pick up?\n")
    if item_name in config.current_room.item_names:
        item = config.current_room.items[item_name]
        config.player.add_to_inv(item)
        config.current_room.items.pop(item_name)
        print(f"\nYou picked up the {item_name}!\n")
    else:
        print("\nThere is no such item!\n")


def search() -> None:
    container_name = input("What would you like to search?\n")
    if container_name in config.current_room.container_names:
        container = config.current_room.containers[container_name]
        if container.contents:
            print(container.search_msg)
            for item in container.contents:
                config.player.add_to_inv(item)
            container.empty()
        else:
            print("\nYou find nothing useful.\n")
    else:
        print("\nInvalid target!\n")


def interact() -> None:
    interact_name = input("What would you like to interact with?\n")
    if interact_name in config.current_room.interactable_names:
        interaction = config.current_room.interactables[interact_name]
        if interaction.is_allowed:
            print(interaction.interact_msg)
            config.player.add_to_inv(interaction.reward)
            interaction.use()
        else:
            print(interaction.depleted_msg)
    else:
        print("\nInvalid target!\n")


def use_item() -> None:
    if config.player.inv:
        item_name = input("Which item would you like to use?\n")
        if item_name in config.player.inv_item_names:
            item_index = config.player.inv_item_names.index(item_name)
            item = config.player.inv[item_index]
            if isinstance(item, HealingItem):
                prev_hp = config.player.hp
                config.player.heal(item.heal_val)
                hp_diff = config.player.hp - prev_hp
                print(f"\nUsing the {item.name}, you regained {hp_diff} HP!")
                item.use()
                if item.is_depleted:
                    print("No more uses left.\n")
                    config.player.remove_from_inv(item)
                else:
                    print(f"Remaining uses: {item.n_uses}\n")
            else:
                print("\nYou cannot use that item!\n")
        else:
            print("\nYou don't own the chosen item!\n")
    else:
        print("\nYou don't own anything!\n")


def show_inventory() -> None:
    if config.player.inv:
        print("\nYour items:")
        i = 0
        for item in config.player.inv:
            if item.name[0] != "_":
                if i in {
                    config.player.weapon_index,
                    config.player.armour_index,
                }:
                    print(item.inv_name + " [Equipped]")
                else:
                    print(item.inv_name)
            i += 1
        print()
    else:
        print("\nYou don't have anything.\n")


def equip() -> None:
    if config.player.inv:
        item_name = input("Which item would you like to equip?\n")
        if item_name in config.player.inv_item_names:
            item_index = config.player.inv_item_names.index(item_name)
            item = config.player.inv[item_index]
            match item:
                case Weapon():
                    config.player.weapon_index = item_index
                    print(f"\nYou equipped the {item.name} as a weapon!\n")
                case Armour():
                    config.player.armour_index = item_index
                    print(f"\nYou equipped the {item.name} as armour!\n")
                case _:
                    print("\nThe chosen item is not equippable!\n")
        else:
            print("\nYou don't have the chosen item!\n")
    else:
        print("\nYou don't have anything!\n")


def unequip_weapon() -> None:
    config.player.weapon_index = None
    print("\nYou unequipped your weapon!\n")


def unequip_armour() -> None:
    config.player.armour_index = None
    print("\nYou unequipped your armour!\n")


def unequip() -> None:
    match (config.player.has_weapon, config.player.has_armour):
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


def health() -> None:
    print(f"\nYou have {config.player.hp}/{config.player.max_hp} HP.\n")


COMMANDS = {
    "look around": look_around,
    "pick up": pick_up,
    "search": search,
    "interact": interact,
    "inventory": show_inventory,
    "equip": equip,
    "unequip": unequip,
    "move": move,
    "health": health,
    "use": use_item,
    "help": help,
    "exit": exit_the_game,
}
COMBAT_COMMANDS = {
    "attack": attack,
    "inventory": show_inventory,
    "use": use_item,
    "equip": equip,
    "unequip": unequip,
    "help": combat_help,
    "exit": exit_the_game,
}
COMBAT_MOVES = {"attack, use, equip, unequip"}
