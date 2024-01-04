"""Tests for combat functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
import functions.command_getters as cmds  # avoids ImportError
from functions.combat_functions import (
    combat,
    enemies,
    get_attack_input,
    attack,
)
from classes.dungeon_content_classes import Room
from classes.character_classes import Enemy, Player
from classes.item_classes import Weapon, Armour
from classes.errors import InvalidEnemyError


def test_combat(monkeypatch) -> None:
    def input_attack(*args) -> str:
        return "attack"

    def input_goblin(*args) -> str:
        return "goblin"

    enemy1 = Enemy("goblin", hp=10, max_hp=10, atk=5, defence=2)
    enemy2 = Enemy(
        "rat",
        hp=1,
        max_hp=1,
        atk=1,
        defence=0,
        attack_msg="The rat bites you!",
        death_msg="The rodent perished!",
    )
    cfg.player = Player(
        hp=20,
        max_hp=20,
        unarmed_atk=6,
        unarmoured_def=1,
        inv=[
            Weapon("stick", atk=9, n_uses=1),
            Armour("magic armour", defence=2, n_uses=1),
        ],
        weapon_index=0,
        armour_index=1,
    )
    cfg.current_room = Room(
        "",
        "",
        "",
        "",
        {},
        enemies={enemy1.name: enemy1, enemy2.name: enemy2},
        combat_msg="A goblin attacks you! There's also a rat there!",
    )
    cfg.combat_round = None
    cfg.game_on = True

    monkeypatch.setattr(cmds, "get_combat_command", input_attack)
    monkeypatch.setattr(builtins, "input", input_goblin)
    combat_log_str = combat()
    expected_log = """A goblin attacks you! There's also a rat there!
COMBAT: ROUND 1

Your health: 20/20 HP
Your weapon: stick (Weapon: 9 ATK, 1 durability)
Your armour: magic armour (Armour: 2 DEF, 1 durability)

Enemies:
- goblin (10/10 HP)
- rat (1/1 HP)

The goblin took 7 damage!
Your stick lost 1 durability.
Your stick's broken.
The goblin attacks!
You took 3 damage!
Your magic armour lost 1 durability.
Your magic armour's broken.
The rat bites you!
You took 0 damage!

COMBAT: ROUND 2

Your health: 17/20 HP
You are unarmed. (6 ATK)
You are unarmoured. (1 DEF)

Enemies:
- goblin (3/10 HP)
- rat (1/1 HP)

The goblin took 4 damage!
The goblin died!
The rat bites you!
You took 0 damage!

COMBAT: ROUND 3

Your health: 17/20 HP
You are unarmed. (6 ATK)
You are unarmoured. (1 DEF)

Enemies:
- rat (1/1 HP)

The rat took 6 damage!
The rodent perished!

You won!"""
    assert combat_log_str == expected_log
    assert cfg.player.hp == 17
    assert cfg.player.inv == []
    assert cfg.player.has_weapon is False
    assert cfg.player.has_armour is False
    assert enemy1.hp == -1
    assert enemy1.is_dead is True
    assert enemy2.hp == -5
    assert enemy2.is_dead is True
    assert cfg.current_room.enemies == {}
    assert cfg.combat_round is None


def test_enemies() -> None:
    enemy1 = Enemy("bad boi", 34, 42, None, 4)
    enemy2 = Enemy("evil guy", 100, 120, 12, None)
    cfg.current_room = Room(
        "",
        "",
        "",
        "",
        {},
        enemies={enemy1.name: enemy1, enemy2.name: enemy2},
        combat_msg="You are ambushed!",
    )
    message = enemies()
    expected_msg = """
Enemies:
- bad boi (34/42 HP)
- evil guy (100/120 HP)"""
    assert message == expected_msg
    return


def test_get_attack_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "slime"

    def valid_input(*args) -> str:
        return "zombie"

    enemy = Enemy("zombie")
    cfg.current_room = Room("", "", "", "", {}, enemies={enemy.name: enemy})

    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidEnemyError):
        get_attack_input()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_attack_input() == enemy.name
    return


def test_attack(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "goblin"

    def input_invincibro(*args) -> str:
        return "invincibro"

    gun = Weapon(
        "gun",
        None,
        n_uses=1,
        use_term="ammo",
        depleted_msg="You ran out of ammo.",
    )
    cfg.player = Player(unarmed_atk=1, inv=[gun], weapon_index=0)
    enemy1 = Enemy("invincibro", 100, 100, defence=None)
    enemy2 = Enemy("duelist", 42, 44, defence=2)
    cfg.current_room = Room(
        "", "", "", "", {}, enemies={enemy1.name: enemy1, enemy2.name: enemy2}
    )

    monkeypatch.setattr(builtins, "input", invalid_input)
    assert isinstance(attack(), InvalidEnemyError)
    assert cfg.player.inv == [gun]
    assert cfg.player.weapon.n_uses == 1
    assert cfg.current_room.enemy_names == [enemy1.name, enemy2.name]
    assert enemy1.hp == 100
    assert enemy2.hp == 42

    monkeypatch.setattr(builtins, "input", input_invincibro)
    expected_msg = """
The invincibro died!
Your gun lost 1 ammo.
You ran out of ammo."""
    message = attack()
    assert message == expected_msg
    assert gun.n_uses == 0
    assert cfg.player.inv == []
    assert enemy1.hp == 0
    assert enemy1.is_dead is True
    assert cfg.current_room.enemies == {enemy2.name: enemy2}
    assert enemy2.hp == 42

    message = attack()
    expected_msg = """
The duelist took 0 damage!"""
    assert message == expected_msg
    assert enemy2.hp == 42
    return
