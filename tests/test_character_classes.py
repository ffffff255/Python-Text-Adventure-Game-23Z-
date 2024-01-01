"""Tests for character classes."""

from classes.character_classes import (
    Enemy,
    Player,
    DEFAULT_PLAYER_ATK,
    DEFAULT_PLAYER_DEF,
)
from classes.item_classes import Item, Weapon, Armour


def test_enemy_take_dmg():
    enemy = Enemy("goblin", 12, 16, 7, 2)
    expected_msg = "\nThe goblin took 3 damage!"
    message = enemy.take_dmg(5)
    assert enemy.hp == 9
    assert enemy.is_dead is False
    assert message == expected_msg

    expected_msg = "\nThe goblin took 11 damage!\nThe goblin died!"
    message = enemy.take_dmg(13)
    assert enemy.hp == -2
    assert enemy.is_dead is True
    assert message == expected_msg


def test_player_inv():
    player = Player()
    junk = Item("pebble")
    weapon1 = Weapon("stick", 6)
    weapon2 = Weapon("dagger", 8)
    armour1 = Armour("vest", 2)
    armour2 = Armour("half-plate", 5)
    assert len(player.inv) == 0
    assert player.has_weapon is False
    assert player.has_armour is False
    assert player.atk == DEFAULT_PLAYER_ATK
    assert player.defence == DEFAULT_PLAYER_DEF

    player.add_to_inv(junk)
    player.add_to_inv(weapon1)
    player.weapon_index = 1
    player.add_to_inv(armour1)
    player.armour_index = 2
    assert player.weapon == weapon1
    assert player.atk == weapon1.atk
    assert player.armour == armour1
    assert player.defence == armour1.defence

    player.remove_from_inv(junk)
    assert player.weapon_index == 0
    assert player.armour_index == 1
    assert player.weapon == weapon1
    assert player.atk == weapon1.atk
    assert player.armour == armour1
    assert player.defence == armour1.defence

    player.add_to_inv(weapon2)
    player.weapon_index = 2
    player.add_to_inv(armour2)
    player.armour_index = 3
    assert player.weapon == weapon2
    assert player.atk == weapon2.atk
    assert player.armour == armour2
    assert player.defence == armour2.defence


def test_player_health():
    player = Player(20, 100, unarmoured_def=2)
    player.heal(None)
    assert player.hp == 100
    assert player.is_alive is True

    player.take_dmg(20)
    assert player.hp == 82

    player.heal(50)
    assert player.hp == 100

    player.take_dmg(120)
    assert player.hp == -18
    assert player.is_alive is False
