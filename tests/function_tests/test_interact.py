"""Tests for "interact" functions."""

import builtins
from pytest import raises
import config_files.cfg as cfg
from functions.interact import get_interact_input, interact
from classes.character_classes import Player
from classes.dungeon_content_classes import Room, Interaction
from classes.item_classes import Item, Weapon
from classes.errors import (
    InvalidInteractionError,
    DepletedInteractionError,
    MissingReqItemError,
)


def test_get_interact_input(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "button"

    def input_lever(*args) -> str:
        return "lever"

    lever = Interaction(
        [Item("_lever_pulled", n_uses=1)],
        "You pulled a lever!",
        "The lever is already pulled!",
        n_uses=1,
    )
    cfg.current_room = Room("", "", "", "", {}, interactions={"lever": lever})
    monkeypatch.setattr(builtins, "input", invalid_input)
    with raises(InvalidInteractionError):
        get_interact_input()

    monkeypatch.setattr(builtins, "input", input_lever)
    assert get_interact_input() == lever

    lever.use()
    monkeypatch.setattr(builtins, "input", input_lever)
    with raises(DepletedInteractionError):
        get_interact_input()
    return


def test_interact(monkeypatch) -> None:
    def invalid_input(*args) -> str:
        return "chest"

    def input_coin_machine(*args) -> str:
        return "coin machine"

    cfg.player = Player(
        inv=[
            Item(
                "coin", n_uses=1, use_msg="Inserted a coin.", depleted_msg=None
            ),
            Item(
                "coin", n_uses=1, use_msg="Inserted a coin.", depleted_msg=None
            ),
        ]
    )
    interact_msg = "The machine's claw drops, and... you won a shotgun!"
    coin_machine = Interaction(
        [Weapon("double-barreled shotgun", 42, n_uses=2)],
        interact_msg,
        "The machine has no more guns.",
        ["coin"],
        "You don't have any coins.",
        3,
    )
    cfg.current_room = Room(
        "", "", "", "", {}, interactions={"coin machine": coin_machine}
    )

    monkeypatch.setattr(builtins, "input", invalid_input)
    assert isinstance(interact(), InvalidInteractionError)
    assert len(cfg.player.inv) == 2
    assert cfg.player.inv[0].name == "coin"
    assert cfg.player.inv[0].n_uses == 1
    assert cfg.player.inv[1].name == "coin"
    assert cfg.player.inv[1].n_uses == 1
    assert len(coin_machine.req_item_names) == 1
    assert coin_machine.n_uses == 3

    monkeypatch.setattr(builtins, "input", input_coin_machine)
    assert interact() == f"""(Inserted a coin.)
{interact_msg}"""
    assert len(cfg.player.inv) == 2
    assert cfg.player.inv[0].name == "coin"
    assert cfg.player.inv[0].n_uses == 1
    assert cfg.player.inv[1].name == "double-barreled shotgun"
    assert len(coin_machine.req_item_names) == 1
    assert coin_machine.n_uses == 2

    assert interact() == f"""(Inserted a coin.)
{interact_msg}"""
    assert len(cfg.player.inv) == 2
    assert cfg.player.inv[0].name == "double-barreled shotgun"
    assert cfg.player.inv[1].name == "double-barreled shotgun"
    assert len(coin_machine.req_item_names) == 1
    assert coin_machine.n_uses == 1

    exception = interact()
    assert isinstance(exception, MissingReqItemError)
    assert str(exception) == "You don't have any coins."
    assert len(cfg.player.inv) == 2
    assert cfg.player.inv[0].name == "double-barreled shotgun"
    assert cfg.player.inv[0].n_uses == 2
    assert cfg.player.inv[1].name == "double-barreled shotgun"
    assert cfg.player.inv[1].n_uses == 2
    assert len(coin_machine.req_item_names) == 1
    assert coin_machine.n_uses == 1

    coin_machine.use()
    exception = interact()
    assert isinstance(exception, DepletedInteractionError)
    assert str(exception) == "The machine has no more guns."
    assert len(cfg.player.inv) == 2
    assert cfg.player.inv[0].name == "double-barreled shotgun"
    assert cfg.player.inv[0].n_uses == 2
    assert cfg.player.inv[1].name == "double-barreled shotgun"
    assert cfg.player.inv[1].n_uses == 2
    assert len(coin_machine.req_item_names) == 1
    assert coin_machine.n_uses == 0
    assert coin_machine.is_depleted is True

    cfg.player.inv[0].use()
    assert cfg.player.inv[0].n_uses != cfg.player.inv[1].n_uses
    return
