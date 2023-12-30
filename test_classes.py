"""Class tests."""

from classes import (
    DEFAULT_PLAYER_ATK,
    DEFAULT_PLAYER_DEF,
    LimitedUses,
    KeyItem,
    Weapon,
    Armour,
    HealingItem,
    Container,
    Connection,
    Enemy,
    Room,
    Player,
    Item,
)


def test_use_object():
    obj = LimitedUses(2)
    obj.use()
    assert obj.n_uses == 1
    assert obj.is_depleted is False
    obj.use()
    assert obj.n_uses == 0
    assert obj.is_depleted is True


def test_key_item_inv_name():
    item = KeyItem("double key", 2)
    assert item.inv_name == "- double key (Key Item, 2 uses)"
    item.use()
    assert item.inv_name == "- double key (Key Item, 1 use)"
    item.use()
    assert item.inv_name == "- double key (Key Item, 0 uses)"


def test_weapon_inv_name():
    weapon = Weapon("sword", 42)
    assert weapon.inv_name == "- sword (Weapon: 42 ATK)"


def test_armour_inv_name():
    armour = Armour("chainmail", 8)
    assert armour.inv_name == "- chainmail (Armour: 8 DEF)"


def test_healing_item_inv_name():
    item1 = HealingItem("potion", 25, 2)
    item2 = HealingItem("full heal potion")
    assert item1.inv_name == "- potion (Consumable: +25 HP, 2 uses)"
    assert (
        item2.inv_name == "- full heal potion (Consumable: full heal, 1 use)"
    )

    item1.use()
    item2.use()
    assert item1.inv_name == "- potion (Consumable: +25 HP, 1 use)"
    assert (
        item2.inv_name == "- full heal potion (Consumable: full heal, 0 uses)"
    )


def test_containers():
    container1 = Container(
        "chest",
        [
            Weapon("sword", 6),
            Armour("plate armour", 20),
            HealingItem("potion", 50),
        ],
    )
    expected_msg1 = """
In the chest you find:
- sword (Weapon: 6 ATK)
- plate armour (Armour: 20 DEF)
- potion (Consumable: +50 HP, 1 use)"""

    container2 = Container(
        "bag",
        [Weapon("cat", 10)],
        "\nYou opened the bag. There's a cat inside.",
    )
    expected_msg2 = """
You opened the bag. There's a cat inside."""

    assert container1.search_msg == expected_msg1
    assert container2.search_msg == expected_msg2

    container1.empty()
    assert container1.is_empty is True
    assert container2.is_empty is False


def test_connections():
    connection1 = Connection("next room", "key")
    connection2 = Connection(
        "ascension", "_worthiness", "\nYou aren't worthy."
    )
    assert connection1.no_req_item_msg is None
    assert connection2.no_req_item_msg == "\nYou aren't worthy."
    assert connection1.req_item_name == "key"
    assert connection2.req_item_name == "_worthiness"

    connection1.open()
    connection2.open()
    assert connection1.req_item_name is None
    assert connection2.req_item_name is None


def test_enemy_take_dmg():
    enemy = Enemy("goblin", 12, 16, 7, 2)
    expected_msg = "\nThe goblin took 3 damage!"
    message = enemy.take_dmg(5)
    assert enemy.hp == 9
    assert enemy.is_dead is False
    assert message == expected_msg

    expected_msg = "\nThe goblin took 11 damage!\nThe goblin died!"
    message = enemy.take_dmg(13)
    assert enemy.hp == -2
    assert enemy.is_dead is True
    assert message == expected_msg


def test_room_messages():
    room = Room(
        "arena",
        "\nYou enter an arena.",
        "\nThe arena is mostly empty.",
        "\nYou return to the arena.",
        {},
        items={
            "rock": Weapon("rock", 6, "a [rock] lying on the ground"),
            "suit of armour": Armour(
                "plate armour", 15, "an abandoned [suit of armour]"
            ),
        },
    )
    expected_entry_msg = "\nYou enter an arena."
    expected_description = """
The arena is mostly empty.
There are some items in the room:
A [rock] lying on the ground,
an abandoned [suit of armour]."""
    assert room.entry_msg == expected_entry_msg
    assert room.total_decription == expected_description

    room.remove_item("rock")
    expected_description = """
The arena is mostly empty.
There are some items in the room:
An abandoned [suit of armour]."""
    assert room.total_decription == expected_description

    room.remove_item("suit of armour")
    expected_description = """
The arena is mostly empty.
There are no items in the room."""
    assert room.total_decription == expected_description

    room.mark_as_explored()
    expected_entry_msg = "\nYou return to the arena."
    assert room.entry_msg == expected_entry_msg


def test_room_remove_enemy():
    room = Room(
        "arena",
        "\nYou enter an arena. Skeletons rise to fight you.",
        "\nThe arena is now littered with broken bones.",
        "\nYou return to your place of valiant victory.",
        {},
        enemies={
            "skeleton warrior": Enemy("skeleton warrior", 15, 15, 4, 4),
            "skeleton archer": Enemy("skeleton archer", 10, 10, 8, 0),
        },
    )
    assert len(room.enemies) == 2

    room.remove_enemy("skeleton archer")
    assert len(room.enemies) == 1

    room.remove_enemy("skeleton warrior")
    assert len(room.enemies) == 0


def test_player_inv():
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


def test_player_health():
    player = Player(20, 100, unarmoured_def=2)
    player.heal()
    assert player.hp == 100
    assert player.is_alive is True

    player.take_dmg(20)
    assert player.hp == 82

    player.heal(50)
    assert player.hp == 100

    player.take_dmg(120)
    assert player.hp == -18
    assert player.is_alive is False
