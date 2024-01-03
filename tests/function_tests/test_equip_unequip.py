"""Tests for "equip"/"unequip" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.equip_unequip import (
    get_equip_input,
    equip,
    check_equipped_items,
    get_unequip_input,
    unequip_weapon,
    unequip_armour,
    unequip,
)
from classes.character_classes import Player
from classes.item_classes import Item, Weapon, Armour, HealingItem
from classes.errors import (
    EmptyInventoryError,
    InvalidInvItemError,
    ItemNotEquippableError,
    NoEquippedItemsError,
    InvalidUnequipInputError,
)


def test_get_equip_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "abc"

    def not_equippable_input(*args) -> str:
        return "apple"

    def sword_input(*args) -> str:
        return "sword"

    def armour_input(*args) -> str:
        return "armour"

    cfg.player = Player()
    with raises(EmptyInventoryError):
        get_equip_input()

    sword = Weapon("sword", 6)
    not_equippable = HealingItem("apple", 10)
    armour = Armour("armour", 4, n_uses=16)
    cfg.player.add_to_inv(sword)
    cfg.player.add_to_inv(not_equippable)
    cfg.player.add_to_inv(armour)

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidInvItemError):
        get_equip_input()

    monkeypatch.setattr(builtins, "input", not_equippable_input)
    with raises(ItemNotEquippableError):
        get_equip_input()

    monkeypatch.setattr(builtins, "input", sword_input)
    assert get_equip_input()[0].name == "sword"

    monkeypatch.setattr(builtins, "input", armour_input)
    assert get_equip_input()[0].name == "armour"
    return


def test_equip(monkeypatch) -> None:
    def input_axe(*args) -> str:
        return "axe"

    def input_chainmail(*args) -> str:
        return "chainmail"

    cfg.player = Player(inv=[Weapon("axe", 7), Armour("chainmail", 4)])

    monkeypatch.setattr(builtins, "input", input_axe)
    expected_msg = """
You equipped the axe as a weapon!"""
    assert equip() == expected_msg

    monkeypatch.setattr(builtins, "input", input_chainmail)
    expected_msg = """
You equipped the chainmail as armour!"""
    assert equip() == expected_msg
    return


def test_check_equipped_items() -> None:
    cfg.player = Player()
    with raises(EmptyInventoryError):
        check_equipped_items()

    cfg.player.add_to_inv(Item("rock"))
    cfg.player.add_to_inv(Weapon("hammer", 8))
    cfg.player.add_to_inv(Armour("shirt", 1, n_uses=3))
    with raises(NoEquippedItemsError):
        check_equipped_items()

    cfg.player.armour_index = 2
    assert check_equipped_items() == (False, True)

    cfg.player.weapon_index = 1
    assert check_equipped_items() == (True, True)

    cfg.player.armour_index = None
    assert check_equipped_items() == (True, False)
    return


def test_get_unequip_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "item"

    def input_weapon(*args) -> str:
        return "weapon"

    def input_armour(*args) -> str:
        return "armour"

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidUnequipInputError):
        get_unequip_input()

    monkeypatch.setattr(builtins, "input", input_weapon)
    assert get_unequip_input() == "weapon"

    monkeypatch.setattr(builtins, "input", input_armour)
    assert get_unequip_input() == "armour"
    return


def test_unequip_weapon() -> None:
    cfg.player = Player(unarmed_atk=4, inv=[Weapon("club", 7)], weapon_index=0)
    assert cfg.player.has_weapon is True
    assert cfg.player.weapon.name == "club"
    assert cfg.player.atk == 7

    expected_msg = "\nYou unequipped your weapon!"
    message = unequip_weapon()
    assert message == expected_msg
    assert cfg.player.weapon_index is None
    assert cfg.player.has_weapon is False
    assert cfg.player.atk == 4
    return


def test_unequip_armour() -> None:
    cfg.player = Player(
        unarmoured_def=-2, inv=[Armour("steel armour", 3)], armour_index=0
    )
    assert cfg.player.has_armour is True
    assert cfg.player.armour.name == "steel armour"
    assert cfg.player.defence == 3

    expected_msg = "\nYou unequipped your armour!"
    message = unequip_armour()
    assert message == expected_msg
    assert cfg.player.armour_index is None
    assert cfg.player.has_armour is False
    assert cfg.player.defence == -2
    return


def test_unequip(monkeypatch) -> None:
    def input_weapon(*args) -> str:
        return "weapon"

    def input_armour(*args) -> str:
        return "armour"

    def invalid_input(*args) -> str:
        return "item"

    cfg.player = Player()
    assert isinstance(unequip(), EmptyInventoryError)

    cfg.player.add_to_inv(Weapon("machete", 7))
    cfg.player.weapon_index = 0
    assert unequip() == "\nYou unequipped your weapon!"
    assert cfg.player.has_weapon is False
    assert cfg.player.weapon_index is None

    cfg.player.add_to_inv(Armour("leather armour", 2))
    cfg.player.armour_index = 1
    assert unequip() == "\nYou unequipped your armour!"
    assert cfg.player.has_armour is False
    assert cfg.player.armour_index is None

    cfg.player.weapon_index = 0
    cfg.player.armour_index = 1
    monkeypatch.setattr(builtins, "input", input_weapon)
    assert unequip() == "\nYou unequipped your weapon!"
    assert cfg.player.has_weapon is False
    assert cfg.player.weapon_index is None

    cfg.player.weapon_index = 0
    cfg.player.armour_index = 1
    monkeypatch.setattr(builtins, "input", input_armour)
    assert unequip() == "\nYou unequipped your armour!"
    assert cfg.player.has_armour is False
    assert cfg.player.armour_index is None

    cfg.player.weapon_index = 0
    cfg.player.armour_index = 1
    monkeypatch.setattr(builtins, "input", invalid_input)
    assert isinstance(unequip(), InvalidUnequipInputError)
    assert cfg.player.has_weapon is True
    assert cfg.player.weapon_index == 0
    assert cfg.player.has_armour is True
    assert cfg.player.armour_index == 1
    return
