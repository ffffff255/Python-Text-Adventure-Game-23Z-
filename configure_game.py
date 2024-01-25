"""File used to conveniently configure the game.

To make your own game, it's recommended to create here
variables for the game's content (e.g. rooms)
and modify the game_config dictionary so that it includes
your variables.
In the game_config dictionary:
- the "player" key's value is the player's state upon starting the game
- the "start room name" key's value is the name of the first room
- the "combat round" key's value is the saved combat round number
    - (if the starting room doesn't have enemies, this won't change anything)
- the "rooms" key's value is a dictionary containing the game's rooms
    - to ensure that all rooms have appropriate keys, create room variables
      in this file and write the key/value pairs with the following format:
      {room.name: room, ...}
      Make sure that the "start room name" key's value is also a .name
      of the game's intended first room.
"""

from json import dump
from classes.character_classes import Enemy, Player
from classes.dungeon_content_classes import (
    Room,
    Connection,
    Container,
    Interaction,
    ExitRoom,
)
from classes.item_classes import Weapon, Armour, HealingItem, Item
import config_files.cfg as cfg

# Create/modify your game's variables in this section:
###############################################################################
dungeon_cell = Room(
    "dungeon cell",
    """You wake up in a cold, dark room.
A thin beam of moonlight shines through a tiny, barred window,
giving you just enough light to see anything.""",
    """
The room is most likely a dungeon cell. There is:
a [bed], which you woke up on,
and a rusty, metal [door] in front of you.""",
    """You return to the cold, dark dungeon cell.""",
    {
        "door": Connection(
            "corridor",
            req_item_names=["cell door key"],
            no_req_item_msg="""
The door is locked. You don't have a key.""",
            unlock_msg="""
You manage to get out of the cell."""
        )
    },
    {
        "bed": Container(
            "bed",
            [Item("cell door key", n_uses=1, use_term=None)],
            search_msg="""
You found a key under the bed.
Perhaps you can escape with it?""",
        )
    },
    {
        "bed": Interaction(
            [
                Weapon(
                    "bed leg",
                    6,
                    item_desc="""
Seems sturdy enough...""",
                    n_uses=2,
                    use_msg=(
                        "You whack the enemy"
                        " with your big stick. It cracks..."
                    ),
                )
            ],
            interact_msg="""
You broke one of the bed's legs and took it.""",
            depleted_msg="""
The bed has no more legs.""",
            n_uses=4,
        )
    },
    {
        "shackles": Armour(
            "shackles",
            1,
            item_desc="""
They are comically large. Might even provide some minimal protection...""",
            placement_desc="a pair of [shackles] in the corner",
            n_uses=1,
            depleted_msg=("You broke free from the shackles"
                          " you just put on yourself. Poetic."),
        ),
        "apple": HealingItem(
            "apple",
            10,
            use_term=None,
            use_msg="""You ate the apple. It's surprisingly tasty.""",
            depleted_msg="""The apple is now in your stomach.""",
            item_desc="""
A rather pretty, red apple. You're getting hungry...""",
            placement_desc="an [apple] on the bed",
        ),
    },
)
corridor = Room(
    "corridor",
    """All you see is a long, dark corridor.""",
    """
The corridor is empty. It seems that there have been other cells
on the left side of it, but they've completely collapsed
and the rubble seems impossible to clear.
The corridor leads into two directions: [forward] and [right].
You may also go back into your cell, through the [door].""",
    """You return to the long corridor.""",
    {
        "door": Connection("dungeon cell"),
        "right": Connection("armoury"),
        "forward": Connection(
            "guard room",
            req_item_names=["axe"],
            no_req_item_msg="""
The door leading forward is boarded up.
You reckon you could get through, if only you had an axe...""",
            unlock_msg="""
You break some boards that were blocking your way through."""
        ),
        "left": Connection("crawling through the rubble"),
    },
)
armoury = Room(
    "armoury",
    """You enter a room with mostly empty armour stands and weapon racks.""",
    """
The room is an armoury of sorts. It's in total disarray,
as it seems to have been ravaged and looted.
You could search the dead [goblin]'s body.
There are no [door]s except the one through which you came in here.""",
    """You return to the armoury.
The goblin's corpse is rotting on the ground.""",
    {"door": Connection("corridor")},
    containers={
        "goblin": Container(
            "goblin",
            [Item("silver key", n_uses=1, use_term=None)],
            search_msg="""
The goblin had a shiny, silver key. Note the past tense used here.
Oddly enough, you don't see anything that could be opened by it
inside this room. Maybe somewhere else...""",
        )
    },
    items={
        "brigandine": Armour(
            "brigandine",
            5,
            item_desc="""
Sturdy and well made. May also provide some warmth in this cold dungeon.""",
            placement_desc="a [brigandine] hanging on one of the stands",
        ),
        "axe": Weapon(
            "axe",
            10,
            item_desc="""
Sharp. Don't cut your finger.""",
            placement_desc="an [axe] leaning against the wall in a corner",
        ),
    },
    enemies={"goblin": Enemy("goblin")},
    combat_msg="""There is also a goblin inside the room.
He notices you, with malicious intent.
""",
)
guard_room = Room(
    "guard room",
    """You enter a large, mostly empty room with a bonfire in the middle.""",
    """
This seems to have been a guard room.
Most of the furniture in here was tossed into the bonfire.
There is a [chest] in the corner,
some weird [scrawlings] on one of the walls,
and a huge, heavy, [metal door].
Freshly killed orc [bodies] lie on the ground.
You can also return to the [corridor].""",
    """You return to the warm guard room.""",
    {
        "corridor": Connection("corridor"),
        "metal door": Connection(
            "emergency exit",
            req_item_names=["_exitpass"],
            no_req_item_msg="""
The door doesn't budge. It doesn't seem to have a lock either...""",
        ),
    },
    containers={
        "chest": Container(
            "chest",
            [
                Item(
                    "big ruby",
                    item_desc="""
Beautiful and shiny. Almost makes you forget what
you had to go through to get it. Almost.""",
                    n_uses=1,
                    use_term=None,
                    use_msg="You insert the gem into the slot.",
                    depleted_msg="It's now magically sealed to the wall.",
                ),
                Item(
                    "piece of chalk",
                    item_desc="""
It's just a small piece of chalk. Smells nice, though.""",
                    n_uses=1,
                    use_term=None,
                    depleted_msg="You used up the entire piece of chalk.",
                ),
                Item(
                    "blood-stained note",
                    item_desc="""
The note reads:
"In case of emergency, insert a precious gem into the EMERGENCY slot."
On the back of the note, there is a runic script,
which roughly translates to "EMERGENCY".
At least you won't have any doubts how to write that.
The blood seems to have been spilled by a papercut.""",
                ),
            ],
            req_item_names=["silver key"],
            no_req_item_msg="""
The chest is locked. You don't have the key.""",
        ),
        "bodies": Container(
            "bodies",
            [
                HealingItem(
                    "carrot",
                    15,
                    2,
                    use_term="bite",
                    use_term_is_countable=True,
                    use_msg="You took a bite of the carrot. Crunchy.",
                    depleted_msg="No more carrot bites left.",
                    item_desc="""
A very long carrot.""",
                ),
                Weapon(
                    "colossal sword",
                    20,
                    item_desc="""
It's massive and brutal. Make sure to wield it with appropriate skill.""",
                ),
            ],
            search_msg="""
You looted the red orc's colossal sword
and the green orc's... carrot.
He might have been vegan. Or just had some eye issues.""",
        ),
    },
    interactions={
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
            req_item_names=["big ruby", "piece of chalk"],
            no_req_item_msg="""
Part of the wall is covered in symbols drawn with chalk.
They seem incomplete, especially since there's a big,
empty slot in the middle. You don't have anything that could help, though.""",
        )
    },
    enemies={
        "green orc": Enemy("green orc", 20, 20, 10, 5),
        "red orc": Enemy("red orc", 15, 15, 20, 2),
    },
    combat_msg="""Two orcs are sitting near the bonfire.
They don't seem very friendly.
""",
)
exit_room = ExitRoom(
    "emergency exit",
    """You notice a colourful light, shining above the metal doorway.
Magical glyphs spark to life and form a chain of letters...
"E M E R G E N C Y  E X I T".
You push the door open and feel the breeze of the sea.

Congratulations, you Escaped the Dungeon!
The game is now over.
""",
)
secret_room = ExitRoom(
    "crawling through the rubble",
    """Despite everything, you attempt to go left, through the pile of rubble.
It takes you a while, but, out of pure desperation, you manage to find
the necessary strength and ultimately prevail in this impossible task.
One of the rooms in the collapsed part of the dungeon has a huge hole,
with a cold wind blowing through it. You pass through the hole
and notice that you're in the middle of a dark forest.

Congratulations, you Escaped the Dungeon in an unorthodox way!
I hope you're content. If not, start over and don't go left.
"""
)

game_config = {
    "player": Player(),
    "start room name": dungeon_cell.name,
    "combat round": None,
    "rooms": {
        dungeon_cell.name: dungeon_cell,
        corridor.name: corridor,
        armoury.name: armoury,
        guard_room.name: guard_room,
        exit_room.name: exit_room,
        secret_room.name: secret_room,
    },
}
###############################################################################


def create_config_file(json_indent=None) -> None:
    with open(cfg.GAME_CONFIG_PATH, "w") as fh:
        dump(game_config, fh, default=vars, indent=json_indent)
    return


if __name__ == "__main__":
    create_config_file()
