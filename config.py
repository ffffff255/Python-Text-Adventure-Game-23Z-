"""Config file, implemented to allow proper sharing of global variables."""

from json import load
from classes.custom_decoder import CustomDecoder
from configure_game import create_config_file


def start_game(new_game: bool = True) -> None:
    if new_game:
        create_config_file()
        file_name = "game_config.json"
    else:
        file_name = "save_file.json"
    with open(file_name) as fh:
        game_config = load(fh, cls=CustomDecoder)
        global player
        player = game_config["player"]
        global start_room_name
        start_room_name = game_config["start room name"]
        global combat_round
        combat_round = game_config["combat round"]
        global room_set
        room_set = game_config["room set"]
    global current_room
    current_room = None
    global game_on
    game_on = True
