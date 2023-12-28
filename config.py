"""Config file, implemented to allow proper sharing of global variables."""

import json
# import rooms
from classes import Player, CustomDecoder


# current_room_name = "dungeon cell"
# current_room = rooms.room_set[current_room_name]
# player = Player()
# game_on = True

with open("room_config.json") as fh:
    game_config = json.load(fh, cls=CustomDecoder)
    start_room_name = game_config[0]
    room_set = game_config[1]

current_room = room_set[start_room_name]
player = Player()
game_on = True

if __name__ == "__main__":
    print(game_config)
