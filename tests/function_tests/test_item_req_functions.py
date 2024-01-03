"""Tests for item requirement functions."""

from pytest import raises
import config_files.cfg as cfg
from functions.item_req_functions import check_req_items, unlock_if_locked
from classes.fundamental_classes import MayRequireItems
from classes.character_classes import Player
from classes.dungeon_content_classes import Interaction
from classes.item_classes import Item
from classes.errors import MissingReqItemError


def test_check_req_items() -> None:
    item_A = Item("A", n_uses=1)
    item_B = Item("B", n_uses=None)
    cfg.player = Player(inv=[item_A, item_B])
    obj = MayRequireItems(["A", "B", "C"])

    with raises(MissingReqItemError):
        check_req_items(obj)
    assert cfg.player.inv == [item_A, item_B]
    assert item_A.n_uses == 1
    assert item_B.n_uses is None

    item_C = Item("C", n_uses=2)
    cfg.player.add_to_inv(item_C)
    assert check_req_items(obj) is None
    assert cfg.player.inv == [item_A, item_B, item_C]
    assert item_A.n_uses == 1
    assert item_B.n_uses is None
    assert item_C.n_uses == 2
    return


def test_unlock_if_locked() -> None:
    item_A = Item("A", n_uses=1)
    hidden_B = Item("_B", n_uses=2)
    hidden_C = Item("_C")
    item_D = Item("D", n_uses=2)
    not_interaction = MayRequireItems(["A", "_B", "_C"])
    interaction = Interaction(
        [Item("E")], "", "", ["_B", "_C", "D"], n_uses=None
    )
    no_req_items = MayRequireItems()
    cfg.player = Player(inv=[item_A, hidden_B, hidden_C, item_D])

    message = unlock_if_locked(not_interaction)
    expected_msg = """(Used the A.)
(No more uses left.)"""
    assert message == expected_msg
    assert cfg.player.inv == [hidden_B, hidden_C, item_D]
    assert hidden_B.n_uses == 1
    assert hidden_C.n_uses is None
    assert item_D.n_uses == 2
    assert not_interaction.req_item_names == []
    assert not_interaction.is_locked is False

    message = unlock_if_locked(interaction)
    expected_msg = """(Used the D.)
(Remaining uses: 1)"""
    assert cfg.player.inv == [hidden_C, item_D]
    assert hidden_C.n_uses is None
    assert item_D.n_uses == 1
    assert interaction.req_item_names == ["_B", "_C", "D"]
    assert interaction.n_uses is None

    assert unlock_if_locked(no_req_items) is None
    return
