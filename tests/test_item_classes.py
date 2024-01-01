"""Tests for item classes."""

from classes.item_classes import Item, Weapon, Armour, HealingItem


def test_key_item_inv_name():
    item = Item("double key", n_uses=2)
    assert item.inv_name == "- double key (2 uses)"
    item.use()
    assert item.inv_name == "- double key (1 use)"
    item.use()
    assert item.inv_name == "- double key (0 uses)"


def test_weapon_inv_name():
    weapon = Weapon("sword", 42)
    assert weapon.inv_name == "- sword (Weapon: 42 ATK)"


def test_armour_inv_name():
    armour = Armour("chainmail", 8)
    assert armour.inv_name == "- chainmail (Armour: 8 DEF)"


def test_healing_item_inv_name():
    item1 = HealingItem("potion", 25, 2)
    item2 = HealingItem("super potion", None)
    assert item1.inv_name == "- potion (Healing Item: +25 HP, 2 uses)"
    assert item2.inv_name == "- super potion (Healing Item: Full Heal, 1 use)"

    item1.use()
    item2.use()
    assert item1.inv_name == "- potion (Healing Item: +25 HP, 1 use)"
    assert item2.inv_name == "- super potion (Healing Item: Full Heal, 0 uses)"
