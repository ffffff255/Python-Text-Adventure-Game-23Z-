"""Makes the save file easily readable."""

import os
from json import load, dump
from config_files.decoder import GameStateDecoder
from config_files.cfg import GAME_CONFIG_PATH, SAVE_FILE_PATH


def main() -> None:
    for file_path in GAME_CONFIG_PATH, SAVE_FILE_PATH:
        if os.path.exists(file_path):
            with open(file_path) as fh:
                game_state = load(fh, cls=GameStateDecoder)
            with open(file_path, "w") as fh:
                dump(game_state, fh, default=vars, indent=4)
    return


if __name__ == "__main__":
    main()
