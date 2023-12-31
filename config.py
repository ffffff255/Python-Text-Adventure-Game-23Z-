"""Config file, implemented to allow proper sharing of global variables."""

import json
from classes.custom_decoder import CustomDecoder
from configure_rooms import create_config_file

create_config_file()
with open("room_config.json") as fh:
    game_config = json.load(fh, cls=CustomDecoder)
    player = game_config[0]
    start_room_name = game_config[1]
    room_set = game_config[2]

current_room = None
game_on = True
