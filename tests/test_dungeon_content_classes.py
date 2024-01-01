"""Tests for dungeon content classes."""

from classes.dungeon_content_classes import Container, Connection, Room
from classes.item_classes import Weapon, Armour, HealingItem
from classes.character_classes import Enemy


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
- potion (Healing Item: +50 HP, 1 use)"""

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
    connection1 = Connection("next room", ["key"])
    connection2 = Connection(
        "ascension", ["_worthiness"], "\nYou aren't worthy."
    )
    assert connection1.no_req_item_msg is None
    assert connection2.no_req_item_msg == "\nYou aren't worthy."
    assert connection1.req_item_names == ["key"]
    assert connection2.req_item_names == ["_worthiness"]

    connection1.unlock()
    connection2.unlock()
    assert connection1.req_item_names == []
    assert connection2.req_item_names == []


def test_room_messages():
    room = Room(
        "empty arena",
        "\nYou enter an arena.",
        "\nThe arena is mostly empty.",
        "\nYou return to the arena.",
        {},
        items={
            "rock": Weapon(
                "rock", 6, placement_desc="a [rock] lying on the ground"
            ),
            "suit of armour": Armour(
                "plate armour",
                15,
                placement_desc="an abandoned [suit of armour]",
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
        "skeleton arena",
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
