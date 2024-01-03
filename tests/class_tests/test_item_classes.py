"""Tests for item classes."""

from classes.item_classes import Item, Weapon, Armour, HealingItem


def test_consumable_item_str() -> None:
    item = Item("double key", n_uses=2)
    assert str(item) == "double key (2 uses)"
    item.use()
    assert str(item) == "double key (1 use)"
    item.use()
    assert str(item) == "double key (0 uses)"

    item = Item("gold", n_uses=2, use_term="")
    assert str(item) == "gold (2)"
    item.use()
    assert str(item) == "gold (1)"
    item.use()
    assert str(item) == "gold (0)"
    return


def test_weapon_str() -> None:
    weapon = Weapon("sword", 42)
    assert str(weapon) == "sword (Weapon: 42 ATK)"

    weapon = Weapon(
        "gun", None, n_uses=2, use_term="ammo", use_term_is_countable=False
    )
    assert str(weapon) == "gun (Weapon: Instakill, 2 ammo)"
    return


def test_armour_str() -> None:
    armour = Armour("chainmail", 8)
    assert str(armour) == "chainmail (Armour: 8 DEF)"

    armour = Armour("crystal plate", None, use_term=None)
    assert str(armour) == "crystal plate (Armour: Invulnerability)"
    return


def test_healing_item_str() -> None:
    item1 = HealingItem(
        "potion", 25, 2, use_term="charge", use_term_is_countable=True
    )
    item2 = HealingItem("super potion", None)
    assert str(item1) == "potion (Healing Item: +25 HP, 2 charges)"
    assert str(item2) == "super potion (Healing Item: Full Heal, 1 use)"

    item1.use()
    item2.use()
    assert str(item1) == "potion (Healing Item: +25 HP, 1 charge)"
    assert str(item2) == "super potion (Healing Item: Full Heal, 0 uses)"
    return
