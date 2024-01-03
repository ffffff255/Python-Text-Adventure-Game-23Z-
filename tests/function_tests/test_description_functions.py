"""Tests for description functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.description_functions import (
    look_around,
    get_inspect_input,
    inspect,
    show_inventory,
    stats,
)
from classes.character_classes import Player
from classes.dungeon_content_classes import Room
from classes.item_classes import Item, Weapon, Armour
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    NoItemDescriptionError,
)


def test_look_around() -> None:
    empty_room = Room("", "", "Room description.", "", {})
    cfg.current_room = empty_room
    expected_msg = "Room description.\nThere are no items in the room."
    assert look_around() == expected_msg

    item1 = Item("", placement_desc="an item on the floor")
    item2 = Item("", placement_desc="another item on the wall")
    room_w_items = Room(
        "",
        "",
        "Room filled with items.",
        "",
        {},
        items={"1": item1, "2": item2},
    )
    cfg.current_room = room_w_items
    expected_msg = """Room filled with items.
There are some items in the room:
An item on the floor,
another item on the wall."""
    assert look_around() == expected_msg
    return


def test_get_inspect_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "inexistent item"

    def no_item_desc_input(*args) -> str:
        return "no desc item"

    def valid_input(*args) -> str:
        return "sword"

    cfg.player = Player()
    with raises(EmptyInventoryError):
        get_inspect_input()

    no_desc_item = Item("no desc item")
    sword = Weapon("sword", None, "It's sharp.")
    cfg.player = Player(inv=[no_desc_item, sword])

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidInvItemError):
        get_inspect_input()

    monkeypatch.setattr(builtins, "input", no_item_desc_input)
    with raises(NoItemDescriptionError):
        get_inspect_input()

    monkeypatch.setattr(builtins, "input", valid_input)
    expected_msg = "It's sharp."
    assert get_inspect_input() == expected_msg
    return


def test_inspect(monkeypatch) -> None:
    def input_paper(*args) -> str:
        return "piece of paper"

    cfg.player = Player()
    assert isinstance(inspect(), EmptyInventoryError)

    cfg.player.add_to_inv(Item("piece of paper", "Test successful!"))
    monkeypatch.setattr(builtins, "input", input_paper)
    assert inspect() == "Test successful!"
    return


def test_show_inventory() -> None:
    cfg.player = Player()
    expected_msg = "\nYou don't have anything."
    assert show_inventory() == expected_msg

    cfg.player.add_to_inv(Item("_hidden"))
    assert show_inventory() == expected_msg

    sword = Weapon("sword", 5)
    cfg.player.add_to_inv(sword)
    cfg.player.add_to_inv(Item("_limited_uses", n_uses=1))
    cfg.player.add_to_inv(Weapon("stick", 1, n_uses=2))
    expected_msg = """
Your items:
- sword (Weapon: 5 ATK)
- stick (Weapon: 1 ATK, 2 durability)"""
    assert show_inventory() == expected_msg

    cfg.player.weapon_index = 3
    expected_msg = """
Your items:
- sword (Weapon: 5 ATK)
- stick (Weapon: 1 ATK, 2 durability) [Equipped]"""
    assert show_inventory() == expected_msg

    cfg.player.remove_from_inv(sword)
    expected_msg = """
Your items:
- stick (Weapon: 1 ATK, 2 durability) [Equipped]"""
    assert show_inventory() == expected_msg
    return


def test_stats() -> None:
    cfg.player = Player(1, 2, 4, 3)
    expected_msg = """
Your health: 1/2 HP
You are unarmed. (4 ATK)
You are unarmoured. (3 DEF)"""
    assert stats() == expected_msg

    cfg.player = Player(50, 100, None, None)
    expected_msg = """
Your health: 50/100 HP
You are unarmed. (Instakill)
You are unarmoured. (Invulnerability)"""
    assert stats() == expected_msg

    cfg.player.add_to_inv(Weapon("dagger", 7))
    cfg.player.weapon_index = 0
    cfg.player.add_to_inv(Armour("cloak of protection", 4, n_uses=1))
    cfg.player.armour_index = 1
    expected_msg = """
Your health: 50/100 HP
Your weapon: dagger (Weapon: 7 ATK)
Your armour: cloak of protection (Armour: 4 DEF, 1 durability)"""
    assert stats() == expected_msg
    return
