"""Main game file."""

import os
import config
import commands
from ascii_art import title_screen


def main() -> None:
    print(title_screen)

    if os.path.exists("save_file.json"):
        try:
            getting_input = True
            while getting_input:
                match input("Load saved game? [Y/N]: "):
                    case "Y" | "y":
                        config.start_game(new_game=False)
                        getting_input = False
                    case "N" | "n":
                        config.start_game(new_game=True)
                        getting_input = False
                    case _:
                        print("Invalid input!")
        except Exception:
            print("An error occured. Removing broken save file...")
            os.remove("save_file.json")
            config.start_game(new_game=True)
    else:
        config.start_game(new_game=True)

    commands.move_to_room(config.start_room_name)

    while config.player.is_alive and config.game_on:
        try:
            cmd = commands.get_player_command()
        except Exception as e:
            print(e)
        else:
            commands.COMMANDS[cmd]()

    if config.game_on is None:  # None value signals completion of the game
        return
    if config.player.is_alive:
        getting_input = True
        while getting_input:
            match input("Save game state? [Y/N]: "):
                case "Y" | "y":
                    commands.save_game()
                    getting_input = False
                case "N" | "n":
                    getting_input = False
                case _:
                    print("Invalid input!")


if __name__ == "__main__":
    main()
