"""Functions used to print descriptions of the game's world."""

import config_files.cfg as cfg
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    NoItemDescriptionError,
)


def look_around() -> str:
    """Print and return the description of the current room."""
    message = cfg.current_room.total_decription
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
    if not cfg.player.inv:
        raise EmptyInventoryError
    item_name = input("Which item would you like to inspect?\n").strip()
    if item_name not in cfg.player.inv_item_names:
        raise InvalidInvItemError
    item = cfg.player.get_inv_item(item_name)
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
    for item in cfg.player.inv:
        if item.name[0] != "_":
            if i in {
                cfg.player.weapon_index,
                cfg.player.armour_index,
            }:
                str_list.append(f"- {item} [Equipped]")
            else:
                str_list.append(f"- {item}")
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
    str_list = [f"\nYour health: {cfg.player.hp}/{cfg.player.max_hp} HP"]
    if cfg.player.has_weapon:
        str_list.append(f"Your weapon: {cfg.player.weapon}")
    else:
        if cfg.player.atk is None:
            str_list.append("You are unarmed. (Instakill)")
        else:
            str_list.append(f"You are unarmed. ({cfg.player.atk} ATK)")
    if cfg.player.has_armour:
        str_list.append(f"Your armour: {cfg.player.armour}")
    else:
        if cfg.player.defence is None:
            str_list.append("You are unarmoured. (Invulnerability)")
        else:
            str_list.append(f"You are unarmoured. ({cfg.player.defence} DEF)")
    message = "\n".join(str_list)
    print(message)
    return message
