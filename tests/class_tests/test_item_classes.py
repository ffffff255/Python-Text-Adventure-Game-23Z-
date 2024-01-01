"""Tests for item classes."""

from classes.item_classes import Item, Weapon, Armour, HealingItem


def test_consumable_item_str() -> None:
    item = Item("double key", n_uses=2)
    assert str(item) == "double key (2 uses)"
    item.use()
    assert str(item) == "double key (1 use)"
    item.use()
    assert str(item) == "double key (0 uses)"
    return


def test_weapon_str() -> None:
    weapon = Weapon("sword", 42)
    assert str(weapon) == "sword (Weapon: 42 ATK)"

    weapon = Weapon("gun", None, n_uses=2)
    assert str(weapon) == "gun (Weapon: Instakill, 2 durability)"
    return


def test_armour_str() -> None:
    armour = Armour("chainmail", 8)
    assert str(armour) == "chainmail (Armour: 8 DEF)"

    armour = Armour("diamond plate", None)
    assert str(armour) == "diamond plate (Armour: Invulnerability)"
    return


def test_healing_item_str() -> None:
    item1 = HealingItem("potion", 25, 2)
    item2 = HealingItem("super potion", None)
    assert str(item1) == "potion (Healing Item: +25 HP, 2 uses)"
    assert str(item2) == "super potion (Healing Item: Full Heal, 1 use)"

    item1.use()
    item2.use()
    assert str(item1) == "potion (Healing Item: +25 HP, 1 use)"
    assert str(item2) == "super potion (Healing Item: Full Heal, 0 uses)"
    return
