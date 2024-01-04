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
            if obj.no_req_item_msg:
                raise MissingReqItemError(obj.no_req_item_msg)
            else:
                raise MissingReqItemError
        item = player_copy.get_inv_item(item_name)
        if item.has_limited_uses:
            item.use()
            if item.is_depleted:
                player_copy.remove_from_inv(item)
    return


def unlock_if_locked(obj: MayRequireItems) -> str | None:
    """Unlock a MayRequireItems object if it's locked.

    Use consumable required items,
    return messages signaling their usage.
    If the object is a Connection,
    also return its unlock message.
    Return None if no items were visibly used
    or if the object wasn't locked.
    Doesn't unlock Interaction objects.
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
                    str_list = []
                    item_use_msg = item.use()
                    if item_use_msg is not None:
                        str_list.append(f"({item_use_msg})")
                    if item.is_depleted:
                        if item.depleted_msg is not None:
                            str_list.append(f"({item.depleted_msg})")
                        cfg.player.remove_from_inv(item)
                    else:
                        if item.remaining_uses_str is not None:
                            str_list.append(f"({item.remaining_uses_str})")
                    if str_list:
                        message = "\n".join(str_list)
                        message_list.append(message)
        if isinstance(obj, Connection) and obj.unlock_msg:
            message_list.append(obj.unlock_msg)
        if not isinstance(obj, Interaction):
            obj.unlock()
    if message_list:
        final_message = "\n".join(message_list)
    else:
        final_message = None
    return final_message
