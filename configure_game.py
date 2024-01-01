"""File used to conveniently configure the game.

Running it makes the config file easily readable.
"""

from json import dump
from classes.character_classes import Enemy, Player
from classes.dungeon_content_classes import (
    Room,
    Connection,
    Container,
    Interaction,
)
from classes.item_classes import Weapon, Armour, HealingItem, Item


dungeon_cell = Room(
    "dungeon cell",
    """
You wake up in a cold, dark room. A thin beam of moonlight shines through
a tiny, barred window, giving you just enough light to see anything.""",
    """
The room is most likely a dungeon cell. There is:
a [bed], which you woke up on,
and a rusty, metal [door] in front of you.""",
    """
You return to the cold, dark dungeon cell.""",
    {
        "door": Connection(
            "corridor",
            ["cell door key"],
            """
The door is locked. You don't have a key.""",
        )
    },
    {
        "bed": Container(
            "bed",
            [Item("cell door key", n_uses=1)],
            """
You found a key under the bed.
Perhaps you can escape with it?""",
        )
    },
    {
        "bed": Interaction(
            [Weapon("bed leg", 6, n_uses=2)],
            """
You broke one of the bed's legs and took it.""",
            """
The bed has no more legs.""",
            n_uses=4,
        )
    },
    {
        "handcuffs": Armour(
            "handcuffs",
            1,
            placement_desc="a pair of [handcuffs] in the corner",
            n_uses=1,
        ),
        "apple": HealingItem(
            "apple", 10, placement_desc="an [apple] on the bed"
        ),
    },
)
corridor = Room(
    "corridor",
    """
You manage to get out of the cell.
All you see is a long, dark corridor.""",
    """
The corridor is empty. It seems that there have been other cells
on the left side of it, but they've completely collapsed
and the rubble is impossible to clear.
The corridor leads into two directions: [forward] and [right].
You may also go back into your cell, through the [door].""",
    """
You return to the long corridor.""",
    {
        "door": Connection("dungeon cell"),
        "right": Connection("armoury"),
        "forward": Connection(
            "guard room",
            ["axe"],
            """
The door leading forward is boarded up.
You reckon you could get through, if only you had an axe...""",
        ),
    },
)
armoury = Room(
    "armoury",
    """
You enter a room with mostly empty armour stands and weapon racks.""",
    """
The room is an armoury of sorts. It's in total disarray,
as it seems to have been ravaged and looted.
You could search the dead [goblin]'s body.
There are no [door]s except the one through which you came in here.""",
    """
You return to the armoury.
The goblin's corpse is rotting on the ground.""",
    {"door": Connection("corridor")},
    {"goblin": Container("goblin", [Item("silver key", n_uses=1)])},
    items={
        "brigandine": Armour(
            "brigandine", 5, "a [brigandine] hanging on one of the stands"
        ),
        "axe": Weapon(
            "axe",
            10,
            "an [axe] leaning against the wall in a corner",
        ),
    },
    enemies={"goblin": Enemy("goblin")},
    combat_msg="""
There is also a goblin inside the room.
He notices you, with malicious intent.""",
)
guard_room = Room(
    "guard room",
    """
You enter a large, mostly empty room with a bonfire in the middle.""",
    """
This seems to have been a guard room.
Most of the furniture in here was tossed into the bonfire.
There is a [chest] in the corner,
some weird [scrawlings] on one of the walls,
and a huge, heavy, [metal door].
Freshly killed orc [bodies] lie on the ground.
You can also return to the [corridor].""",
    """
You return to the warm guard room.""",
    {"corridor": Connection("corridor")},
    {
        "chest": Container(
            "chest",
            [
                Item("a big ruby", n_uses=1),
                Item("a piece of chalk", n_uses=1),
                Item("a blood-stained note"),
            ],
            req_item_names=["silver key"],
            no_req_item_msg="\nThe chest is locked. You don't have the key.",
        ),
        "bodies": Container(
            "bodies", [HealingItem("carrot", 15), Weapon("greatsword", 15)]
        ),
    },
    {
        "scrawlings": Interaction(
            [Item("_exitpass", n_uses=1)],
            """
You notice that the markings on the wall are unfinished runes.
The runes circle around an empty slot, shaped like the ruby you found.
You complete the runes and insert the gem into the slot.
The giant door creaks...""",
            """
A faint magical aura emanates from the rune markings.
You can't do anything more.""",
            ["a big ruby", "a piece of chalk"],
            """
Part of the wall is covered in symbols drawn with chalk.
They seem incomplete, especially since there's a big,
empty slot in the middle. You don't have anything that could help, though.""",
        )
    },
    enemies={
        "green orc": Enemy("green orc", 20, 20, 10, 5),
        "red orc": Enemy("red orc", 15, 15, 20, 2),
    },
    combat_msg="""
Two orcs are sitting near the bonfire.
They don't seem very friendly.""",
)

game_config = {
    "player": Player(),
    "start room name": "dungeon cell",
    "combat round": None,
    "room set": {
        "dungeon cell": dungeon_cell,
        "corridor": corridor,
        "armoury": armoury,
        "guard room": guard_room,
    },
}


def create_config_file(json_indent=None) -> None:
    with open("game_config.json", "w") as fh:
        dump(game_config, fh, default=vars, indent=json_indent)


if __name__ == "__main__":
    create_config_file(4)
