"""Functions used to execute the "(un)equip" player commands."""

import config_files.cfg as cfg
from classes.item_classes import Item, Weapon, Armour
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    ItemNotEquippableError,
    NoEquippedItemsError,
    InvalidUnequipInputError,
)


def get_equip_input() -> tuple[Item, int]:
    """Return item inputted by the player and its index in the inventory.

    Raise EmptyInventoryError if the player has an empty inventory.
    Raise InvalidInvItemError if the inputted name doesn't match
    the player's inventory's item names.
    Raise ItemNotEquippableError if the chosen item isn't equippable.
    """
    if not cfg.player.inv:
        raise EmptyInventoryError
    item_name = input("Which item would you like to equip?\n").strip()
    if item_name not in cfg.player.inv_item_names:
        raise InvalidInvItemError
    item, item_index = cfg.player.get_inv_item(item_name, True)
    if not isinstance(item, (Weapon, Armour)):
        raise ItemNotEquippableError
    return item, item_index


def equip() -> str | Exception:
    """Prompt input and equip the chosen item, if it's in the inventory.

    Print and return an exception object if an exception occurs.
    Print and return a message signaling successful equipping.
    """
    try:
        item, item_index = get_equip_input()
    except Exception as e:
        print(e)
        return e
    match item:
        case Weapon():
            cfg.player.weapon_index = item_index
            message = f"\nYou equipped the {item.name} as a weapon!"
        case Armour():
            cfg.player.armour_index = item_index
            message = f"\nYou equipped the {item.name} as armour!"
    print(message)
    return message


def check_equipped_items() -> tuple[bool, bool]:
    """Check what kinds of items the player has equipped.

    Raise NoEquippedItemsError if the player has no equipped items.
    """
    if not cfg.player.inv:
        raise EmptyInventoryError
    equipment_status = cfg.player.equipment_status
    if equipment_status == (False, False):
        raise NoEquippedItemsError
    return equipment_status


def get_unequip_input() -> str:
    """Return type of item to be unequipped, inputted by the player.

    Raise InvalidUnequipInputError if the inputted type
    is neither "weapon" nor "armour".
    """
    item_type = input("Unequip weapon or armour?\n").strip()
    if item_type not in {"weapon", "armour"}:
        raise InvalidUnequipInputError
    return item_type


def unequip_weapon() -> str:
    cfg.player.weapon_index = None
    message = "\nYou unequipped your weapon!"
    print(message)
    return message


def unequip_armour() -> str:
    cfg.player.armour_index = None
    message = "\nYou unequipped your armour!"
    print(message)
    return message


def unequip() -> str | Exception:
    """Prompt input and unequip chosen item.

    If the player only has one item type equipped
    (only weapon or only armour), unequip that.
    Print and return an exception object if an exception occurs.
    Otherwise, return the message printed for the player
    by the unequip_weapon or unequip_armour function.
    """
    try:
        equipment_status = check_equipped_items()
        match equipment_status:
            case (True, False):
                message = unequip_weapon()
            case (False, True):
                message = unequip_armour()
            case (True, True):
                item_type = get_unequip_input()
                match item_type:
                    case "weapon":
                        message = unequip_weapon()
                    case "armour":
                        message = unequip_armour()
    except Exception as e:
        print(e)
        return e
    return message
