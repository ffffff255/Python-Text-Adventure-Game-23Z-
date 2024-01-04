"""Functions used to execute the "move" player command."""

import config_files.cfg as cfg
from .item_req_functions import check_req_items, unlock_if_locked
from . import combat_functions as c_fun
from classes.dungeon_content_classes import Connection, ExitRoom
from classes.errors import InvalidDirectionError


def get_move_input() -> Connection:
    """Return connection inputted by the player and its req item names.

    Raise InvalidDirectionError if the input doesn't match
    the current room's connection names.
    """
    direction = input("Where would you like to go?\n").strip()
    if direction not in cfg.current_room.connection_names:
        raise InvalidDirectionError
    return cfg.current_room.connections[direction]


def move_to_room(room_name: str) -> str:
    """Set the current room to the room with the given name.

    Print and return the new room's entry message.
    End the game if the new room is the exit room.
    Initiate combat if there are enemies in the new room.
    """
    cfg.current_room = cfg.rooms[room_name]
    if isinstance(cfg.current_room, ExitRoom):
        cfg.game_on = None
        message = cfg.current_room.end_msg
        print(message)
        return message
    message = cfg.current_room.entry_msg
    print(message)
    if cfg.current_room.enemies:
        c_fun.combat()
    return message


def move() -> str | Exception:
    """Prompt input and move the player to another room.

    Set the current room to the chosen connection's next room,
    if the player has the required item or the connection is unlocked.
    Print and return an exception object if an exception occurs.
    Otherwise, print and return a message
    describing the player's movement.
    """
    try:
        connection = get_move_input()
        check_req_items(connection)
    except Exception as e:
        print(e)
        return e
    str_list = []
    unlock_msg = unlock_if_locked(connection)
    if unlock_msg is None:
        print()
        str_list.append("")
    else:
        print(unlock_msg)
        str_list.append(unlock_msg)
    cfg.current_room.mark_as_explored()
    str_list.append(move_to_room(connection.next_room_name))
    message = "\n".join(str_list)
    return message
