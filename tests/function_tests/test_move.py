"""Tests for "move" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
import functions.command_getters as cmds  # avoids ImportError
from functions.move import get_move_input, move_to_room, move
from classes.dungeon_content_classes import Room, Connection, ExitRoom
from classes.character_classes import Player
from classes.item_classes import Item
from classes.errors import InvalidDirectionError, MissingReqItemError


def shut_up_flake() -> None:
    cmds.help()
    return


def test_get_move_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "window"

    def valid_input(*args) -> str:
        return "next room"

    connection = Connection("next room")
    cfg.current_room = Room(
        "current room", "", "", "", {"next room": connection}
    )

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidDirectionError):
        get_move_input()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_move_input() == connection
    return


def test_move_to_room() -> None:
    room = Room(
        "regular room",
        "You entered a room for the first time.",
        "",
        "You entered the room once more.",
        {},
    )
    exit_room = ExitRoom("finish line", "This is the end.")
    cfg.rooms = {room.name: room, exit_room.name: exit_room}
    cfg.current_room = None
    cfg.game_on = True

    message = move_to_room("regular room")
    expected_msg = "You entered a room for the first time."
    assert message == expected_msg
    assert cfg.game_on is True

    room.mark_as_explored()
    message = move_to_room("regular room")
    expected_msg = "You entered the room once more."
    assert message == expected_msg
    assert cfg.game_on is True

    message = move_to_room("finish line")
    expected_msg = "This is the end."
    assert message == expected_msg
    assert cfg.game_on is None
    return


def test_move(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "jump"

    def input_door(*args) -> str:
        return "door"

    def input_forward(*args) -> str:
        return "forward"

    item1_2 = Item("key", n_uses=1)
    item2_3 = Item("lantern", n_uses=1, use_msg=None, depleted_msg=None)
    connection1_2 = Connection(
        "other room",
        ["key"],
        "You don't have a key.",
        "You unlocked the door.",
    )
    connection2_1 = Connection("start room")
    connection2_3 = Connection(
        "exit room",
        ["lantern"],
        "It's dark. You need light.",
        "You move forward with the lantern you found.",
    )
    room1 = Room(
        "start room",
        "",
        "",
        "You returned to the beginning.",
        {"door": connection1_2},
    )
    room2 = Room(
        "other room",
        "You entered another room.",
        "",
        "You returned to the other room.",
        {"door": connection2_1, "forward": connection2_3},
    )
    room3 = ExitRoom("exit room", "You reached the exit.")
    cfg.rooms = {room1.name: room1, room2.name: room2, room3.name: room3}
    cfg.current_room = room1
    cfg.player = Player()
    cfg.game_on = True

    monkeypatch.setattr(builtins, "input", invalid_input)
    exception = move()
    assert isinstance(exception, InvalidDirectionError)
    assert cfg.current_room == room1
    assert cfg.game_on is True

    cfg.player.add_to_inv(item2_3)
    monkeypatch.setattr(builtins, "input", input_forward)
    exception = move()
    assert isinstance(exception, InvalidDirectionError)
    assert cfg.current_room == room1
    assert connection2_3.is_locked is True
    assert cfg.player.inv == [item2_3]
    assert item2_3.n_uses == 1
    assert cfg.game_on is True

    monkeypatch.setattr(builtins, "input", input_door)
    exception = move()
    assert isinstance(exception, MissingReqItemError)
    assert str(exception) == "You don't have a key."
    assert cfg.current_room == room1
    assert connection1_2.is_locked is True
    assert cfg.player.inv == [item2_3]
    assert item2_3.n_uses == 1
    assert cfg.game_on is True

    cfg.player.add_to_inv(item1_2)
    monkeypatch.setattr(builtins, "input", input_forward)
    exception = move()
    assert isinstance(exception, InvalidDirectionError)
    assert cfg.current_room == room1
    assert connection1_2.is_locked is True
    assert connection2_3.is_locked is True
    assert cfg.player.inv == [item2_3, item1_2]
    assert item2_3.n_uses == 1
    assert item1_2.n_uses == 1

    monkeypatch.setattr(builtins, "input", input_door)
    message = move()
    expected_msg = """(Used the key.)
(No more uses left.)
You unlocked the door.
You entered another room."""
    assert message == expected_msg
    assert cfg.current_room == room2
    assert connection1_2.is_locked is False
    assert connection2_3.is_locked is True
    assert cfg.player.inv == [item2_3]
    assert item1_2.n_uses == 0
    assert item2_3.n_uses == 1
    assert cfg.game_on is True

    monkeypatch.setattr(builtins, "input", input_door)
    message = move()
    expected_msg = "\nYou returned to the beginning."
    assert message == expected_msg
    assert cfg.current_room == room1

    monkeypatch.setattr(builtins, "input", input_door)
    message = move()
    expected_msg = "\nYou returned to the other room."
    assert message == expected_msg
    assert cfg.current_room == room2

    cfg.player.remove_from_inv(item2_3)
    monkeypatch.setattr(builtins, "input", input_forward)
    exception = move()
    assert isinstance(exception, MissingReqItemError)
    assert str(exception) == "It's dark. You need light."
    assert cfg.current_room == room2
    assert cfg.game_on is True

    cfg.player.add_to_inv(item2_3)
    monkeypatch.setattr(builtins, "input", input_forward)
    message = move()
    expected_msg = """You move forward with the lantern you found.
You reached the exit."""
    assert message == expected_msg
    assert cfg.current_room == room3
    assert cfg.player.inv == []
    assert item2_3.n_uses == 0
    assert cfg.game_on is None
    return
