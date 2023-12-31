"""Tests for fundamental classes."""

from classes.fundamental_classes import MayHaveLimitedUses


def test_use_object():
    obj = MayHaveLimitedUses(2)
    obj.use()
    assert obj.n_uses == 1
    assert obj.is_depleted is False
    obj.use()
    assert obj.n_uses == 0
    assert obj.is_depleted is True
