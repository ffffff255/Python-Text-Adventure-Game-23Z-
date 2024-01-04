"""Main game file."""

import config_files.cfg as cfg
import functions.command_getters as cmds
from functions.move import move_to_room
from functions.save_exit_game import save_game


def main() -> None:
    title_screen = cfg.title_screen()
    if title_screen is not None:
        print(title_screen)

    cfg.check_save_file()

    move_to_room(cfg.start_room_name)

    while cfg.player.is_alive and cfg.game_on:
        try:
            cmd = cmds.get_player_command()
        except Exception as e:
            print(e)
        else:
            cmds.COMMANDS[cmd]()

    if cfg.game_on is None:  # None value signals completion of the game
        return
    if cfg.player.is_alive:
        getting_input = True
        while getting_input:
            match input("Save game state? [Y/N]: ").strip():
                case "Y" | "y":
                    save_game()
                    getting_input = False
                case "N" | "n":
                    getting_input = False
                case _:
                    print("Invalid input!")
    return


if __name__ == "__main__":
    main()
