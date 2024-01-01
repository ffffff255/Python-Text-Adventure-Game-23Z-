"""Functions used to print descriptions of the game's world."""

import config
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    NoItemDescriptionError,
)


def look_around() -> str:
    """Print and return the description of the current room."""
    message = config.current_room.total_decription
    print(message)
    return message


def get_inspect_input() -> str:
    """Return description of item inputted by the player.

    Raise EmptyInventoryError if the player's inventory is empty.
    Raise InvalidInvItemError if the inputted name doesn't match
    the player's inventory's item names.
    Raise NoItemDescriptionError if the inputted item
    doesn't have a description.
    """
    if not config.player.inv:
        raise EmptyInventoryError
    item_name = input("Which item would you like to inspect?\n")
    if item_name not in config.player.inv_item_names:
        raise InvalidInvItemError
    item = config.player.get_inv_item(item_name)
    if item.item_desc is None:
        raise NoItemDescriptionError
    return item.item_desc


def inspect() -> str | Exception:
    """Prompt input and inspect the chosen Item object.

    Print and return the object's description, if it has one
    and if it's in the player's inventory.
    Print and return an exception object if an exception occurs.
    """
    try:
        item_desc = get_inspect_input()
    except Exception as e:
        print(e)
        return e
    print(item_desc)
    return item_desc


def show_inventory() -> str:
    """Print and return the player's inventory, except hidden items."""
    str_list = ["\nYour items:"]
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


def stats() -> str:
    """Print and return player HP, ATK, DEF and equipped items."""
    str_list = [f"\nYour health: {config.player.hp}/{config.player.max_hp}HP"]
    if config.player.has_weapon:
        weapon_str = f"Your weapon: {config.player.weapon.name} "
    else:
        weapon_str = "You are unarmed. "
    atk_str = f"({config.player.atk} ATK)"
    str_list.append(weapon_str + atk_str)
    if config.player.has_armour:
        armour_str = f"Your armour: {config.player.armour.name} "
    else:
        armour_str = "You are unarmoured. "
    def_str = f"({config.player.defence} DEF)"
    str_list.append(armour_str + def_str)
    message = "\n".join(str_list)
    print(message)
    return message
