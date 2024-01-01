"""Functions used to execute the "move" player command."""

import config
from .mayreqitems_functions import check_req_items, unlock_if_locked
from .combat_functions import combat
from classes.dungeon_content_classes import Connection, ExitRoom
from classes.errors import InvalidDirectionError


def get_move_input() -> Connection:
    """Return connection inputted by the player and its req item names.

    Raise InvalidDirectionError if the input doesn't match
    the current room's connection names.
    """
    direction = input("Where would you like to go?\n")
    if direction not in config.current_room.connection_names:
        raise InvalidDirectionError
    return config.current_room.connections[direction]


def move_to_room(room_name: str) -> str:
    """Set the current room to the room with the given name.

    Print (and return) the new room's entry message.
    Initiate combat if there are enemies in the new room.
    """
    config.current_room = config.room_set[room_name]
    if isinstance(config.current_room, ExitRoom):
        config.game_on = None
        message = config.current_room.end_msg
        print(message)
        return message
    message = config.current_room.entry_msg
    print(message)
    if config.current_room.enemies:
        combat()
    return message


def move() -> None | Exception:
    """Prompt input and move the player to another room.

    Set the current room to the chosen connection's next room,
    if the player has the required item or the connection is unlocked.
    Print and return an exception object if an exception occurs.
    """
    try:
        connection = get_move_input()
        check_req_items(connection)
    except Exception as e:
        print(e)
        return e
    unlock_if_locked(connection)
    config.current_room.mark_as_explored()
    move_to_room(connection.next_room_name)
    return
