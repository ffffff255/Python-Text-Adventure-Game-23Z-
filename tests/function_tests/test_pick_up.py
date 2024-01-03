"""Tests for "pick up" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.pick_up import get_pick_up_input, pick_up
from classes.character_classes import Player
from classes.dungeon_content_classes import Room
from classes.item_classes import Item, Weapon
from classes.errors import InvalidLooseItemError


def test_get_pick_up_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "sword"

    def valid_input(*args) -> str:
        return "shortsword"

    shortsword = Weapon("shortsword", 6)
    cfg.current_room = Room(
        "", "", "", "", {}, items={shortsword.name: shortsword}
    )

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidLooseItemError):
        get_pick_up_input()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_pick_up_input() == shortsword
    return


def test_pick_up(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "ruby"

    def input_rock(*args) -> str:
        return "rock"

    def input_emerald(*args) -> str:
        return "emerald"

    no_desc = Item("rock")
    with_desc = Item("emerald", "Very pretty.")
    cfg.current_room = Room(
        "",
        "",
        "",
        "",
        {},
        items={no_desc.name: no_desc, with_desc.name: with_desc},
    )
    cfg.player = Player()

    monkeypatch.setattr(builtins, "input", invalid_input)
    exception = pick_up()
    assert isinstance(exception, InvalidLooseItemError)
    assert cfg.player.inv == []
    assert cfg.current_room.items == {
        no_desc.name: no_desc,
        with_desc.name: with_desc,
    }

    monkeypatch.setattr(builtins, "input", input_emerald)
    message = pick_up()
    expected_msg = """
You picked up the emerald!
Very pretty."""
    assert message == expected_msg
    assert cfg.player.inv == [with_desc]
    assert cfg.current_room.items == {no_desc.name: no_desc}

    monkeypatch.setattr(builtins, "input", input_rock)
    message = pick_up()
    expected_msg = """
You picked up the rock!"""
    assert message == expected_msg
    assert cfg.player.inv == [with_desc, no_desc]
    assert cfg.current_room.items == {}
    return
