"""Tests for fundamental classes."""

from classes.fundamental_classes import (
    MayHaveLimitedUses,
    MayRequireItems,
)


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
    obj = MayRequireItems(["a", "b"])
    assert obj.is_locked is True

    obj.unlock()
    assert obj.req_item_names == []
    assert obj.is_locked is False
    return
