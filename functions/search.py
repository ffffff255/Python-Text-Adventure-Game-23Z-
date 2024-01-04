"""Functions used to execute the "search" player command."""

import config_files.cfg as cfg
from .item_req_functions import check_req_items, unlock_if_locked
from classes.dungeon_content_classes import Container
from classes.errors import InvalidContainerError, EmptyContainerError


def get_search_input() -> Container:
    """Return container inputted by the player and its key item name.

    Raise InvalidContainerError if the inputted name
    doesn't match the current room's container names.
    Raise EmptyContainerError if the chosen container
    is empty.
    """
    container_name = input("What would you like to search?\n").strip()
    if container_name not in cfg.current_room.container_names:
        raise InvalidContainerError
    container = cfg.current_room.containers[container_name]
    if container.is_empty:
        raise EmptyContainerError
    return container


def search() -> str | Exception:
    """Prompt input and search the chosen container object.

    Move the object's contents to the player's inventory,
    if the object is inside the current room and isn't empty.
    Print and return an exception object if an exception occurs.
    Otherwise, print and return a message signaling the action.
    """
    try:
        container = get_search_input()
        check_req_items(container)
    except Exception as e:
        print(e)
        return e
    str_list = []
    unlock_msg = unlock_if_locked(container)
    if unlock_msg is not None:
        str_list.append(unlock_msg)
    str_list.append(container.search_msg)
    for item in container.contents:
        cfg.player.add_to_inv(item)
    container.empty()
    message = "\n".join(str_list)
    print(message)
    return message
