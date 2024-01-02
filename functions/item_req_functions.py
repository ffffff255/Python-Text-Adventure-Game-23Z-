"""Functions related to unlocking MayRequireItems objects."""

from copy import deepcopy
import config_files.cfg as cfg
from classes.fundamental_classes import MayRequireItems
from classes.dungeon_content_classes import Interaction
from classes.errors import MissingKeyItemError


def check_req_items(obj: MayRequireItems) -> None:
    """Check if the player is able to fulfill the object's item requirements.

    Create a copy of the player for the check so that the player
    doesn't lose their limited use items after a failed check.
    Raise MissingKeyItemError if the object is locked
    and the player doesn't have the required items.
    """
    req_item_names = obj.req_item_names
    player_copy = deepcopy(cfg.player)
    for item_name in req_item_names:
        if item_name not in player_copy.inv_item_names:
            raise MissingKeyItemError(obj.no_req_item_msg)
        item = player_copy.get_inv_item(item_name)
        if item.has_limited_uses:
            item.use()
            if item.is_depleted:
                player_copy.remove_from_inv(item)
    return


def unlock_if_locked(obj: MayRequireItems) -> None:
    """Unlock a MayRequireItems object if it's locked.

    Use consumable required items and print messages signaling their usage.
    """
    if obj.is_locked:
        for item_name in obj.req_item_names:
            item = cfg.player.get_inv_item(item_name)
            if item.has_limited_uses:
                if item_name[0] == "_":
                    item.use()
                    if item.is_depleted:
                        cfg.player.remove_from_inv(item)
                else:
                    print(f"({item.use()})")
                    if item.is_depleted:
                        print(f"({item.depleted_msg})")
                        cfg.player.remove_from_inv(item)
                    else:
                        print(f"(Remaining uses: {item.n_uses})")
        if not isinstance(obj, Interaction):
            obj.unlock()
    return
