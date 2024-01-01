"""Makes the save file easily readable."""

from json import load, dump
from classes.custom_decoder import CustomDecoder
import config_files.cfg as cfg


def main() -> None:
    with open(cfg.SAVE_FILE_PATH) as fh:
        game_state = load(fh, cls=CustomDecoder)
    with open(cfg.SAVE_FILE_PATH, "w") as fh:
        dump(game_state, fh, default=vars, indent=4)
    return


if __name__ == "__main__":
    main()
