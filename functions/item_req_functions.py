"""Functions related to unlocking MayRequireItems objects."""

from copy import deepcopy
import config_files.cfg as cfg
from classes.fundamental_classes import MayRequireItems
from classes.dungeon_content_classes import Interaction, Connection
from classes.errors import MissingReqItemError


def check_req_items(obj: MayRequireItems) -> None:
    """Check if the player is able to fulfill the object's item requirements.

    Create a copy of the player for the check so that the player
    doesn't lose their limited use items after a failed check.
    Raise MissingReqItemError if the object is locked
    and the player doesn't have the required items.
    """
    req_item_names = obj.req_item_names
    player_copy = deepcopy(cfg.player)
    for item_name in req_item_names:
        if item_name not in player_copy.inv_item_names:
            raise MissingReqItemError(obj.no_req_item_msg)
        item = player_copy.get_inv_item(item_name)
        if item.has_limited_uses:
            item.use()
            if item.is_depleted:
                player_copy.remove_from_inv(item)
    return


def unlock_if_locked(obj: MayRequireItems) -> str | None:
    """Unlock a MayRequireItems object if it's locked.

    Use consumable required items,
    return and print messages signaling their usage.
    Return None if no visible items were used.
    """
    message_list = []
    if obj.is_locked:
        for item_name in obj.req_item_names:
            item = cfg.player.get_inv_item(item_name)
            if item.has_limited_uses:
                if item_name[0] == "_":
                    item.use()
                    if item.is_depleted:
                        cfg.player.remove_from_inv(item)
                else:
                    str_list = [f"({item.use()})"]
                    if item.is_depleted:
                        str_list.append(f"({item.depleted_msg})")
                        cfg.player.remove_from_inv(item)
                    else:
                        str_list.append(f"(Remaining uses: {item.n_uses})")
                    message = "\n".join(str_list)
                    message_list.append(message)
        if isinstance(obj, Connection) and obj.unlock_msg is not None:
            message_list.append(obj.unlock_msg)
        if not isinstance(obj, Interaction):
            obj.unlock()
    if message_list:
        final_message = "\n".join(message_list)
    else:
        final_message = None
    if final_message is not None:
        print(final_message)
    return final_message
