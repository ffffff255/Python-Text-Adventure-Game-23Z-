"""Config file, implemented to properly allow sharing global variables."""
import rooms
from classes import Player


current_room_name = "dungeon cell"
current_room = rooms.room_set[current_room_name]
player = Player()
game_on = True
