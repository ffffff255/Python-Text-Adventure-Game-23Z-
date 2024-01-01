"""Functions used to execute the "pick up" player command."""

import config_files.cfg as cfg
from classes.item_classes import Item
from classes.errors import InvalidLooseItemError


def get_pick_up_input() -> Item:
    """Return loose item inputted by the player.

    Raise InvalidLooseItemError if the inputted name
    doesn't match the current room's item names.
    """
    item_name = input("Which item would you like to pick up?\n")
    if item_name not in cfg.current_room.item_names:
        raise InvalidLooseItemError
    return cfg.current_room.items[item_name]


def pick_up() -> None | Exception:
    """Prompt input and pick up the chosen Item object.

    Add the object to the player's inventory, if it's in the current room.
    Print the item's description, if it has one.
    Print and return an exception object if an exception occurs.
    """
    try:
        item = get_pick_up_input()
    except Exception as e:
        print(e)
        return e
    cfg.player.add_to_inv(item)
    cfg.current_room.remove_item(item.name)
    print(f"\nYou picked up the {item.name}!")
    if item.item_desc is not None:
        print(item.item_desc)
    return
