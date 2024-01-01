"""Config file, implemented to allow proper sharing of global variables.

Contains functions used when the player runs the game.py file.
"""

import os
from json import load
from classes.custom_decoder import CustomDecoder
from configure_game import create_config_file

TITLE_SCREEN_PATH = "config_files/title_screen.txt"
GAME_CONFIG_PATH = "config_files/game_config.json"
SAVE_FILE_PATH = "config_files/save_file.json"


def title_screen() -> str | None:
    """Return title screen string.

    Return None if title screen file doesn't exist.
    """
    if not os.path.exists(TITLE_SCREEN_PATH):
        return None
    with open(TITLE_SCREEN_PATH) as fh:
        output = fh.read()
    return output


def check_save_file() -> None:
    """Check if save file exists and start the game.

    If the save file exists, ask the player if they want
    to load the game state from the save file.
    If an exception occurs during loading, remove the save file
    and start a new game.
    If the save file doesn't exist, instantly start a new game.
    """
    if os.path.exists(SAVE_FILE_PATH):
        try:
            getting_input = True
            while getting_input:
                match input("Load saved game? [Y/N]: "):
                    case "Y" | "y":
                        start_game(new_game=False)
                        getting_input = False
                    case "N" | "n":
                        start_game(new_game=True)
                        getting_input = False
                    case _:
                        print("Invalid input!")
        except Exception:
            print("An error occured. Removing broken save file...")
            os.remove(SAVE_FILE_PATH)
            start_game(new_game=True)
    else:
        start_game(new_game=True)
    return


def start_game(new_game: bool = True) -> None:
    """Start the game.

    Create/overwrite and load the game_config file
    if new_game is True.
    Load the save_file file if new_game is False.
    Create global config variables:
    player (Player): determines the player character's state
    start_room_name (str): determines which room the game should start in
    combat_round (None | int): if it isn't None, the player starts the game
    in combat with the saved combat round number
    rooms (dict[str, Room | ExitRoom]): dictionary of the game's rooms
    """
    if new_game:
        create_config_file()
        file_path = GAME_CONFIG_PATH
    else:
        file_path = SAVE_FILE_PATH
    with open(file_path) as fh:
        game_config = load(fh, cls=CustomDecoder)
        global player
        player = game_config["player"]
        global start_room_name
        start_room_name = game_config["start room name"]
        global combat_round
        combat_round = game_config["combat round"]
        global rooms
        rooms = game_config["rooms"]
    global current_room
    current_room = None
    global game_on
    game_on = True
