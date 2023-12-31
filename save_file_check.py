"""Makes the save file easily readable."""

from json import load, dump
from classes.custom_decoder import CustomDecoder

if __name__ == "__main__":
    with open("save_file.json") as fh:
        game_state = load(fh, cls=CustomDecoder)
    with open("save_file.json", "w") as fh:
        dump(game_state, fh, default=vars, indent=4)
