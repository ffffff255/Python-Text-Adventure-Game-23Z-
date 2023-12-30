"""Main game file."""

import commands
import config
from ascii_art import title_screen
from configure_rooms import main as configure_rooms


def main() -> None:
    print(title_screen)
    configure_rooms()
    commands.move_to_room(config.start_room_name)
    while config.player.is_alive and config.game_on:
        try:
            player_command = commands.get_player_command()
        except Exception as e:
            print(e)
        else:
            commands.COMMANDS.get(player_command)()


if __name__ == "__main__":
    main()
