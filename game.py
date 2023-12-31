"""Main game file."""

import config
import commands
from ascii_art import title_screen


def main() -> None:
    print(title_screen)
    commands.move_to_room(config.start_room_name)
    while config.player.is_alive and config.game_on:
        try:
            cmd = commands.get_player_command()
        except Exception as e:
            print(e)
        else:
            commands.COMMANDS.get(cmd)()


if __name__ == "__main__":
    main()
