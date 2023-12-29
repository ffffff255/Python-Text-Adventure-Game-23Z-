"""Config file, implemented to allow proper sharing of global variables."""

import json
from classes import Player, CustomDecoder

with open("room_config.json") as fh:
    game_config = json.load(fh, cls=CustomDecoder)
    start_room_name = game_config[0]
    room_set = game_config[1]

current_room = None
player = Player()
game_on = True
