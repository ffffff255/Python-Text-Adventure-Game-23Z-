"""Functions used to save or exit the game."""

from json import dump
import config


def save_game() -> None:
    with open("save_file.json", "w") as fh:
        game_state = {
            "player": config.player,
            "start room name": config.current_room.name,
            "combat round": config.combat_round,
            "room set": config.room_set,
        }
        dump(game_state, fh, default=vars)


def exit_game() -> None:
    config.game_on = False
