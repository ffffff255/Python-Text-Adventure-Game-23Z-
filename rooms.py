from classes import Room

dungeon_cell = Room(
    "dungeon cell",
    """
You wake up in a cold, [dark room]. A thin beam of moonlight shines through
a tiny, barred window, giving you just enough light to see anything.
""",
    """
The room is most likely a [dungeon cell]. There is:
a [bed], which you woke up on,
a rusty, metal [door] in front of you,
and a pair of [handcuffs] in the corner.
""",
    """
You return to the cold, dark [dungeon cell].
""",
)
corridor = Room(
    "corridor",
    """
You manage to get out of the cell.
All you see is a long, dark [corridor].
""",
    """
The [corridor] is empty.
""",
    """
You return to the long [corridor].
""",
)

room_set = {
    "dark room": dungeon_cell,
    "dungeon cell": dungeon_cell,
    "corridor": corridor,
}
