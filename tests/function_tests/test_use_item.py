"""Tests for "use" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.use_item import get_use_item_input, use_item
from classes.character_classes import Player
from classes.item_classes import Weapon, HealingItem
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    ItemNotHealingItemError,
    DepletedConsumableError,
)


def test_get_use_item_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "shrubbery"

    def input_sword(*args) -> str:
        return "sword"

    def input_potion(*args) -> str:
        return "potion"

    sword = Weapon("sword", 4, n_uses=4)
    potion = HealingItem("potion", 5, n_uses=1)
    cfg.player = Player()

    monkeypatch.setattr(builtins, "input", input_potion)
    with raises(EmptyInventoryError):
        get_use_item_input()

    cfg.player.add_to_inv(sword)
    cfg.player.add_to_inv(potion)
    monkeypatch.setattr(builtins, "input", input_sword)
    with raises(ItemNotHealingItemError):
        get_use_item_input()

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidInvItemError):
        get_use_item_input()

    monkeypatch.setattr(builtins, "input", input_potion)
    assert get_use_item_input() == potion

    potion.use()
    monkeypatch.setattr(builtins, "input", input_potion)
    with raises(DepletedConsumableError):
        get_use_item_input()
    assert cfg.player.inv == [sword]
    return


def test_use_item(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "shrubbery"

    def input_sword(*args) -> str:
        return "sword"

    def input_potion(*args) -> str:
        return "potion"

    def input_magic_horn(*args) -> str:
        return "magic horn"

    sword = Weapon("sword", 4, n_uses=4)
    potion = HealingItem(
        "potion",
        None,
        n_uses=2,
        use_msg="You drank the potion.",
        use_term="gulp",
    )
    hidden_depleted_msg = HealingItem("potion", -20, 1, depleted_msg=None)
    hidden_rem_uses_msg = HealingItem(
        "potion",
        10,
        2,
        use_term=None,
        use_msg="You have no idea how much more you can drink.",
    )
    amalthea = HealingItem(
        "magic horn", None, None, use_msg="You feel immense power!"
    )
    cfg.player = Player(hp=10, max_hp=100)

    monkeypatch.setattr(builtins, "input", input_potion)
    exception = use_item()
    assert isinstance(exception, EmptyInventoryError)

    cfg.player.add_to_inv(sword)
    cfg.player.add_to_inv(potion)
    monkeypatch.setattr(builtins, "input", invalid_input)
    exception = use_item()
    assert isinstance(exception, InvalidInvItemError)

    monkeypatch.setattr(builtins, "input", input_sword)
    exception = use_item()
    assert isinstance(exception, ItemNotHealingItemError)

    monkeypatch.setattr(builtins, "input", input_potion)
    message = use_item()
    expected_msg = """
You drank the potion.
You regained 90 HP!
1 remaining gulp."""
    assert message == expected_msg
    assert cfg.player.hp == 100
    assert cfg.player.inv == [sword, potion]

    message = use_item()
    expected_msg = """
You drank the potion.
You regained 0 HP!
No more gulps left."""
    assert message == expected_msg
    assert cfg.player.hp == 100
    assert cfg.player.inv == [sword]

    cfg.player.add_to_inv(hidden_depleted_msg)
    message = use_item()
    expected_msg = """
Used the potion.
You lost 20 HP!"""
    assert message == expected_msg
    assert cfg.player.hp == 80
    assert cfg.player.inv == [sword]

    cfg.player.add_to_inv(hidden_rem_uses_msg)
    message = use_item()
    expected_msg = """
You have no idea how much more you can drink.
You regained 10 HP!"""
    assert message == expected_msg
    assert cfg.player.hp == 90
    assert cfg.player.inv == [sword, hidden_rem_uses_msg]

    cfg.player.add_to_inv(amalthea)
    monkeypatch.setattr(builtins, "input", input_magic_horn)
    message = use_item()
    expected_msg = """
You feel immense power!
You regained 10 HP!"""
    assert message == expected_msg
    assert cfg.player.hp == 100
    assert cfg.player.inv == [sword, hidden_rem_uses_msg, amalthea]
    return
