"""Functions used to execute the "use" player command."""

import config_files.cfg as cfg
from classes.item_classes import HealingItem
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    ItemNotHealingItemError,
    DepletedConsumableError,
)


def get_use_item_input() -> HealingItem:
    """Return consumable item inputted by the player.

    Raise EmptyInventoryError if the player's inventory is empty.
    Raise InvalidInvItemError if the inputted name doesn't match
    the player's inventory's item names.
    Raise ItemNotConsumableError if the inputted item
    isn't consumable.
    Remove item from inventory and raise DepletedConsumableError
    if the item is depleted.
    """
    if not cfg.player.inv:
        raise EmptyInventoryError
    item_name = input("Which item would you like to use?\n").strip()
    if item_name not in cfg.player.inv_item_names:
        raise InvalidInvItemError
    item = cfg.player.get_inv_item(item_name)
    if not isinstance(item, HealingItem):
        raise ItemNotHealingItemError
    if item.is_depleted:
        cfg.player.remove_from_inv(item)
        raise DepletedConsumableError
    return item


def use_item() -> str | Exception:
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
    str_list = [""]
    use_msg = item.use()
    if use_msg is not None:
        str_list.append(use_msg)
    heal_msg = cfg.player.heal(item.heal_val)
    str_list.append(heal_msg)
    if item.is_depleted:
        if item.depleted_msg is not None:
            str_list.append(item.depleted_msg)
        cfg.player.remove_from_inv(item)
    else:
        if item.remaining_uses_str is not None:
            str_list.append(item.remaining_uses_str)
    message = "\n".join(str_list)
    print(message)
    return message
