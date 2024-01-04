"""Tests for character classes."""

from classes.character_classes import (
    Enemy,
    Player,
    DEFAULT_PLAYER_ATK,
    DEFAULT_PLAYER_DEF,
)
from classes.item_classes import Item, Weapon, Armour


def test_enemy_take_dmg() -> None:
    enemy = Enemy("goblin", 12, 16, 7, 2)
    message = enemy.take_dmg(5)
    expected_msg = "\nThe goblin took 3 damage!"
    assert enemy.hp == 9
    assert enemy.is_dead is False
    assert message == expected_msg

    message = enemy.take_dmg(13)
    expected_msg = "\nThe goblin took 11 damage!\nThe goblin died!"
    assert enemy.hp == -2
    assert enemy.is_dead is True
    assert message == expected_msg

    invuln_enemy = Enemy("rock", 1, 1, 0, None)
    message = invuln_enemy.take_dmg(100)
    expected_msg = "\nThe rock is invulnerable!"
    assert invuln_enemy.hp == 1
    assert invuln_enemy.is_dead is False
    assert message == expected_msg
    return


def test_enemy_take_none_dmg() -> None:
    regular_enemy = Enemy("big goblin", 20, 37, 4, 21)
    message = regular_enemy.take_dmg(None)
    expected_msg = "\nThe big goblin died!"
    assert regular_enemy.hp == 0
    assert regular_enemy.is_dead is True
    assert message == expected_msg

    invuln_enemy = Enemy("diamond goblin", 10, 15, 7, None)
    message = invuln_enemy.take_dmg(None)
    expected_msg = "\nThe diamond goblin died!"
    assert invuln_enemy.hp == 0
    assert invuln_enemy.is_dead is True
    assert message == expected_msg
    return


def test_player_inv() -> None:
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
    return


def test_player_health() -> None:
    player = Player(20, 100, unarmoured_def=2)
    message = player.heal(None)
    expected_msg = "You regained 80 HP!"
    assert player.hp == 100
    assert player.is_alive is True
    assert message == expected_msg

    message = player.take_dmg(20)
    expected_msg = "You took 18 damage!"
    assert player.hp == 82
    assert player.is_alive is True
    assert message == expected_msg

    message = player.heal(50)
    expected_msg = "You regained 18 HP!"
    assert player.hp == 100
    assert player.is_alive is True
    assert message == expected_msg

    message = player.take_dmg(120)
    expected_msg = "You took 118 damage!\nYou died!"
    assert player.hp == -18
    assert player.is_alive is False
    assert message == expected_msg

    message = player.heal(None)
    expected_msg = "You regained 118 HP!"
    assert player.hp == 100
    assert player.is_alive is True
    assert message == expected_msg

    message = player.take_dmg(None)
    expected_msg = "You died!"
    assert player.hp == 0
    assert player.is_alive is False
    assert message == expected_msg

    invuln_player = Player(50, 77, 1, None)
    message = invuln_player.take_dmg(144)
    expected_msg = "You are invulnerable!"
    assert invuln_player.hp == 50
    assert invuln_player.is_alive is True
    assert message == expected_msg

    message = invuln_player.heal(200)
    expected_msg = "You regained 27 HP!"
    assert invuln_player.hp == 77
    assert invuln_player.is_alive is True
    assert message == expected_msg

    message = invuln_player.take_dmg(None)
    expected_msg = "You are invulnerable!"
    assert invuln_player.hp == 77
    assert invuln_player.is_alive is True
    assert message == expected_msg
    return


def test_armour_damage() -> None:
    player = Player(
        hp=42,
        max_hp=44,
        unarmed_atk=3,
        unarmoured_def=7,
        inv=[
            Armour(
                "crystal armour",
                None,
                n_uses=2,
                use_msg="Your armour gains some new cracks...",
                depleted_msg="Your armour shattered!",
            )
        ],
        armour_index=0,
    )
    message = player.take_dmg(None)
    expected_msg = """You are invulnerable!
Your armour gains some new cracks..."""
    assert player.hp == 42
    assert player.is_alive is True
    assert message == expected_msg

    message = player.take_dmg(60)
    expected_msg = """You are invulnerable!
Your armour gains some new cracks...
Your armour shattered!"""
    assert player.hp == 42
    assert player.is_alive is True
    assert message == expected_msg

    message = player.take_dmg(None)
    expected_msg = "You died!"
    assert player.hp == 0
    assert player.is_alive is False
    assert message == expected_msg
    return
