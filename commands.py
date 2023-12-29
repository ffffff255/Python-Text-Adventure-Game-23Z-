"""Functions used to execute player commands."""

import config
from classes import (
    Connection,
    Container,
    Interaction,
    Item,
    Weapon,
    Armour,
    HealingItem,
)
import errors


def wrong_command() -> None:
    print(
        "\nThis command does not exist, type 'help' for the list of commands."
    )


def exit_the_game() -> None:
    config.game_on = False


def help() -> None:
    print("\nCommand list:")
    for command in COMMANDS:
        print(command)


def combat_help() -> None:
    print("\nCombat command list:")
    for command in COMBAT_COMMANDS:
        print(command)


def get_combat_command() -> None:
    pass


def combat() -> None:
    """Initiate combat.

    Print round counters, player ATK/DEF, player/enemy HP values,
    and prompt for player command input until either side is defeated.
    """
    print("\nYou entered combat!")
    round_i = 1
    while config.player.is_alive and config.current_room.enemies:
        print(f"ROUND {round_i}")
        stats()
        enemies()
        player_turn = True
        while player_turn:
            player_command = input("\nYour turn, what do you do?\n")
            command_executed = COMBAT_COMMANDS.get(
                player_command, wrong_command
            )()
            if not config.game_on:
                return
            if player_command in COMBAT_MOVES and command_executed:
                player_turn = False
        for enemy in config.current_room.enemies.values():
            print(f"The {enemy.name} attacks!")
            config.player.take_dmg(enemy.atk)
        print()
        round_i += 1
    if not config.current_room.enemies:
        print("You won!")


def move_to_room(room_name: str) -> None:
    config.current_room = config.room_set[room_name]
    print(config.current_room.entry_msg)
    if config.current_room.enemies:
        combat()


def get_move_input() -> tuple[Connection, str]:
    direction = input("Where would you like to go?\n")
    if direction not in config.current_room.connection_names:
        raise errors.InvalidDirectionError
    connection = config.current_room.connections[direction]
    key_item_name = connection.req_item_name
    if key_item_name and key_item_name not in config.player.inv_item_names:
        raise errors.MissingKeyItemError(connection.no_req_item_msg)
    return (connection, key_item_name)


def move() -> None | Exception:
    """Prompt input and move the player to another location.

    Set the current room to the chosen Connection's next room,
    if the player has the required item or the Connection is open.
    """
    try:
        connection, key_item_name = get_move_input()
    except Exception as e:
        print(e)
        return e
    if key_item_name:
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
    config.current_room.mark_as_explored()
    move_to_room(connection.next_room_name)


def enemies() -> None:
    """Print enemy names and HP values."""
    print("\nEnemies:")
    for enemy in config.current_room.enemies.values():
        print(f"- {enemy.name} ({enemy.hp}/{enemy.max_hp} HP)")


def get_attack_input() -> str:
    enemy_name = input("Which enemy would you like to attack?\n")
    if enemy_name not in config.current_room.enemy_names:
        raise errors.InvalidEnemyError
    return enemy_name


def attack() -> None | Exception:
    """Deal player ATK damage to the enemy.

    Prompt input to select the enemy if there are multiple enemies.
    """
    if len(config.current_room.enemies) == 1:
        enemy_name = config.current_room.enemy_names[0]
    else:
        try:
            enemy_name = get_attack_input()
        except Exception as e:
            print(e)
            return e
    enemy = config.current_room.enemies[enemy_name]
    enemy.take_dmg(config.player.atk)
    if enemy.is_dead:
        config.current_room.enemies.pop(enemy_name)


def look_around() -> None:
    """Print the description of the current room."""
    print(config.current_room.total_decription)


def get_pick_up_input() -> Item:
    item_name = input("Which item would you like to pick up?\n")
    if item_name not in config.current_room.item_names:
        raise errors.InvalidLooseItemError
    return config.current_room.items[item_name]


def pick_up() -> None | Exception:
    """Prompt input and pick up the chosen Item object.

    Add the object to the player's inventory, if it's in the current room.
    """
    try:
        item = get_pick_up_input()
    except Exception as e:
        print(e)
        return e
    config.player.add_to_inv(item)
    config.current_room.items.pop(item.name)
    print(f"\nYou picked up the {item.name}!")


def get_search_input() -> Container:
    container_name = input("What would you like to search?\n")
    if container_name not in config.current_room.container_names:
        raise errors.InvalidContainerError
    container = config.current_room.containers[container_name]
    if container.is_empty:
        raise errors.EmptyContainerError
    return container


def search() -> None | Exception:
    """Prompt input and search the chosen Container object.

    Move the object's contents to the player's inventory,
    if the object is inside the current room and isn't empty.
    """
    try:
        container = get_search_input()
    except Exception as e:
        print(e)
        return e
    print(container.search_msg)
    for item in container.contents:
        config.player.add_to_inv(item)
    container.empty()


def get_interact_input() -> Interaction:
    interaction_name = input("What would you like to interact with?\n")
    if interaction_name not in config.current_room.interaction_names:
        raise errors.InvalidInteractionError
    interaction = config.current_room.interactions[interaction_name]
    if interaction.is_depleted:
        raise errors.DepletedInteractionError(interaction.depleted_msg)
    return interaction


def interact() -> None | Exception:
    """Prompt input and interact with the chosen Interaction object.

    Reduce the object's uses and grant the player the interaction reward,
    if the object is inside the current room and still has some uses left.
    """
    try:
        interaction = get_interact_input()
    except Exception as e:
        print(e)
        return e
    print(interaction.interact_msg)
    config.player.add_to_inv(interaction.reward)
    interaction.use()


def get_item(item_name: str) -> Item:
    item_index = config.player.inv_item_names.index(item_name)
    return config.player.inv[item_index]


def get_use_item_input() -> Item:
    if not config.player.inv:
        raise errors.EmptyInventoryError
    item_name = input("Which item would you like to use?\n")
    if item_name not in config.player.inv_item_names:
        raise errors.InvalidInvItemError
    item = get_item(item_name)
    if not isinstance(item, HealingItem):
        raise errors.ItemNotConsumableError
    return item


def use_item() -> None | Exception:
    """Prompt input and use the chosen item to heal the player.

    Reduce the item's uses and heal the player
    with the item's heal value, if the item is in the inventory.
    Remove the item from the inventory if it's depleted.
    """
    try:
        item = get_use_item_input()
    except Exception as e:
        print(e)
        return e
    prev_hp = config.player.hp
    config.player.heal(item.heal_val)
    hp_diff = config.player.hp - prev_hp
    print(f"\nUsing the {item.name}, you regained {hp_diff} HP!")
    item.use()
    if item.is_depleted:
        print("No more uses left.")
        config.player.remove_from_inv(item)
    else:
        print(f"Remaining uses: {item.n_uses}")


def show_inventory() -> None:
    """Print the player's inventory, except hidden items."""
    str_list = ["\nYour items:",]
    i = 0
    for item in config.player.inv:
        if item.name[0] != "_":
            if i in {
                config.player.weapon_index,
                config.player.armour_index,
            }:
                str_list.append(f"{item.inv_name} [Equipped]")
            else:
                str_list.append(f"{item.inv_name}")
        i += 1
    if len(str_list) == 1:
        message = "\nYou don't have anything."
        print(message)
        return message
    message = "\n".join(str_list)
    print(message)
    return message


def get_equip_input() -> tuple[Item, int]:
    if not config.player.inv:
        raise errors.EmptyInventoryError
    item_name = input("Which item would you like to equip?\n")
    if item_name not in config.player.inv_item_names:
        raise errors.InvalidInvItemError
    item_index = config.player.inv_item_names.index(item_name)
    item = config.player.inv[item_index]
    if not isinstance(item, (Weapon, Armour)):
        raise errors.ItemNotEquippableError
    return (item, item_index)


def equip() -> None | Exception:
    """Prompt input and equip the chosen item, if it's in the inventory."""
    try:
        item, item_index = get_equip_input()
    except Exception as e:
        print(e)
        return e
    match item:
        case Weapon():
            config.player.weapon_index = item_index
            print(f"\nYou equipped the {item.name} as a weapon!")
        case Armour():
            config.player.armour_index = item_index
            print(f"\nYou equipped the {item.name} as armour!")


def unequip_weapon() -> None:
    config.player.weapon_index = None
    print("\nYou unequipped your weapon!")


def unequip_armour() -> None:
    config.player.armour_index = None
    print("\nYou unequipped your armour!")


def unequip() -> None:
    """Prompt input and unequip chosen item.

    If the player only has one item type equipped
    (only weapon or only armour), unequip that.
    If the player has nothing equipped, print
    an error message.
    """
    match (config.player.has_weapon, config.player.has_armour):
        case (False, False):
            print("\nYou don't have anything equipped!")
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
                    print("\nInvalid input!")


def stats() -> None:
    """Print player HP, ATK, DEF and equipped items."""
    print(f"\nYour health: {config.player.hp}/{config.player.max_hp}HP")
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


COMMANDS = {
    "look around": look_around,
    "pick up": pick_up,
    "search": search,
    "interact": interact,
    "inventory": show_inventory,
    "equip": equip,
    "unequip": unequip,
    "move": move,
    "stats": stats,
    "use": use_item,
    "help": help,
    "exit": exit_the_game,
}
"""Commands usable outside of combat."""

COMBAT_COMMANDS = {
    "enemies": enemies,
    "attack": attack,
    "inventory": show_inventory,
    "stats": stats,
    "use": use_item,
    "equip": equip,
    "unequip": unequip,
    "help": combat_help,
    "exit": exit_the_game,
}
"""Commands usable in combat."""

COMBAT_MOVES = {"attack", "use", "equip", "unequip"}
"""Commands which end the player's turn."""
