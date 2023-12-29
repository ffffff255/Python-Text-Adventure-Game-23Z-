"""File used to conveniently configure dungeon rooms."""

import json
from classes import (
    Room,
    Connection,
    Container,
    Interaction,
    Weapon,
    Armour,
    HealingItem,
    KeyItem,
    Enemy,
    Item,
)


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
            "cell door key",
            """
The door is locked. You don't have a key.""",
        )
    },
    {
        "bed": Container(
            "bed",
            [KeyItem("cell door key")],
            """
You found a key under the bed.
Perhaps you can escape with it?""",
        )
    },
    {
        "bed": Interaction(
            Weapon("bed leg", 6),
            """
You broke one of the bed's legs and took it.""",
            """
The bed has no more legs.""",
            4,
        )
    },
    {
        "handcuffs": Armour(
            "handcuffs", 1, "a pair of [handcuffs] in the corner"
        ),
        "apple": HealingItem("apple", 10, room_desc="an [apple] on the bed"),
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
        "forward": Connection("guard room"),
    },
)
armoury = Room(
    "armoury",
    """
You enter a room with mostly empty armour stands and weapon racks.
There is also a goblin inside the room.
He notices you, with malicious intent.""",
    """
The room is an armoury of sorts. It's in total disarray,
as it seems to have been ravaged and looted.
You could search the dead [goblin]'s body.
There are no [door]s except the one through which you came in here.""",
    """
You return to the armoury.
The goblin's corpse is rotting on the ground.""",
    {"door": Connection("corridor")},
    {"goblin": Container("goblin", [KeyItem("silver key")])},
    items={
        "brigandine": Armour(
            "brigandine", 5, "a [brigandine] hanging on one of the stands"
        ),
        "shortsword": Weapon(
            "shortsword",
            10,
            "a [shortsword] leaning against the wall in a corner",
        ),
    },
    enemies={"goblin": Enemy("goblin")},
)
guard_room = Room(
    "guard room",
    """
You enter a large, mostly empty room with a bonfire in the middle.
Two orcs are sitting near the bonfire.
They don't seem very friendly.""",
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
                KeyItem("a big ruby and a piece of chalk"),
                Item("a blood-stained note"),
            ],
            req_item_name="silver key",
            no_req_item_msg="\nThe chest is locked. You don't have the key.",
        ),
        "bodies": Container(
            "bodies", [HealingItem("carrot", 15), Weapon("battleaxe", 15)]
        ),
    },
    {
        "scrawlings": Interaction(
            KeyItem("_doorpass"),
            """
You notice that the markings on the wall are unfinished runes.
The runes circle around an empty slot, shaped like the ruby you found.
You complete the runes and insert the gem into the slot.
The giant door creaks...""",
            """
A faint magical aura emanates from the rune markings.
You can't do anything more.""",
            req_item_name="a big ruby and a piece of chalk",
            no_req_item_msg="""
Part of the wall is covered in symbols drawn with chalk.
They seem incomplete, especially since there's a big,
empty slot in the middle. You don't have anything that could help, though.""",
        )
    },
    enemies={
        "green orc": Enemy("green orc", 20, 10, 5),
        "red orc": Enemy("red orc", 15, 20, 2),
    },
)

room_set = {
    "dungeon cell": dungeon_cell,
    "corridor": corridor,
    "armoury": armoury,
    "guard room": guard_room,
}

start_room_name = "dungeon cell"


if __name__ == "__main__":
    # print(json.dumps(room_set, default=vars, indent=4))
    with open("room_config.json", "w") as fh:
        game_config = [start_room_name, room_set]
        json.dump(game_config, fh, default=vars, indent=4)
