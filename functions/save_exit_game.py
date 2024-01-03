"""Functions used to save or exit the game."""

from json import dump
import config_files.cfg as cfg


def save_game() -> str:
    with open(cfg.SAVE_FILE_PATH, "w") as fh:
        game_state = {
            "player": cfg.player,
            "start room name": cfg.current_room.name,
            "combat round": cfg.combat_round,
            "rooms": cfg.rooms,
        }
        dump(game_state, fh, default=vars)
    message = "\nSuccessfully saved the game!"
    print(message)
    return message


def exit_game() -> None:
    cfg.game_on = False
    return
