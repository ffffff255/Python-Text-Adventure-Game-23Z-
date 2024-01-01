"""Tests for fundamental classes."""

from classes.fundamental_classes import (
    MayHaveLimitedUses,
    MayRequireItems,
)
from classes.item_classes import Item


def test_use_object() -> None:
    obj = MayHaveLimitedUses(2)
    obj.use()
    assert obj.n_uses == 1
    assert obj.is_depleted is False
    obj.use()
    assert obj.n_uses == 0
    assert obj.is_depleted is True
    return


def test_unlock_object() -> None:
    obj = MayRequireItems([Item("a"), Item("b")])
    assert obj.is_locked is True

    obj.unlock()
    assert obj.is_locked is False
    return
