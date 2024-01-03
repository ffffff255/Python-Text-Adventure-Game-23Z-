"""Tests for "search" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.search import get_search_input, search
from classes.character_classes import Player
from classes.dungeon_content_classes import Container, Room
from classes.item_classes import Item, Weapon
from classes.errors import (
    InvalidContainerError,
    EmptyContainerError,
    MissingReqItemError,
)


def test_get_search_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "wardrobe"

    def valid_input(*args) -> str:
        return "chest"

    chest = Container("chest", [Item("gold bar")])
    cfg.current_room = Room("", "", "", "", {}, containers={chest.name: chest})

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidContainerError):
        get_search_input()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_search_input() == chest

    chest.empty()
    monkeypatch.setattr(builtins, "input", valid_input)
    with raises(EmptyContainerError):
        get_search_input()
    return


def test_search(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "room"

    def input_locked_chest(*args) -> str:
        return "locked chest"

    def input_body(*args) -> str:
        return "body"

    gold = Item("gold", use_term="", n_uses=24)
    no_req_item_msg = "The chest is locked. You need something to open it..."
    locked_chest = Container(
        "locked chest",
        [gold],
        "You open the chest. It's full of riches!",
        ["crowbar"],
        no_req_item_msg,
    )
    depleted_msg = (
        "The crowbar seems to have been fragile. It broke in half. Life."
    )
    crowbar = Weapon(
        "crowbar",
        3,
        n_uses=1,
        use_term=None,
        depleted_msg=depleted_msg,
    )
    body = Container(
        "body", [crowbar], "You free the man's body of his belongings."
    )
    cfg.player = Player()
    cfg.current_room = Room(
        "",
        "",
        "",
        "",
        {},
        containers={locked_chest.name: locked_chest, body.name: body},
    )

    monkeypatch.setattr(builtins, "input", invalid_input)
    exception = search()
    assert isinstance(exception, InvalidContainerError)

    monkeypatch.setattr(builtins, "input", input_locked_chest)
    exception = search()
    assert isinstance(exception, MissingReqItemError)
    assert str(exception) == no_req_item_msg
    assert locked_chest.is_locked is True
    assert locked_chest.is_empty is False
    assert cfg.player.inv == []

    monkeypatch.setattr(builtins, "input", input_body)
    message = search()
    expected_msg = "You free the man's body of his belongings."
    assert message == expected_msg
    assert body.is_empty is True
    assert cfg.player.inv == [crowbar]

    monkeypatch.setattr(builtins, "input", input_body)
    exception = search()
    assert isinstance(exception, EmptyContainerError)
    assert cfg.player.inv == [crowbar]
    assert crowbar.n_uses == 1

    monkeypatch.setattr(builtins, "input", input_locked_chest)
    message = search()
    expected_msg = ("(The crowbar seems to have been fragile."
                    " It broke in half. Life.)"
                    "\nYou open the chest. It's full of riches!")
    assert message == expected_msg
    assert locked_chest.is_locked is False
    assert locked_chest.is_empty is True
    assert crowbar.n_uses == 0
    assert cfg.player.inv == [gold]
    return
