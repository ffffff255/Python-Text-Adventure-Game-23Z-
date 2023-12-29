"""Main game file."""

import commands
import config


def main() -> None:
    commands.move_to_room(config.start_room_name)
    while config.player.is_alive and config.game_on:
        player_command = input("\nWhat do you do?\n")
        commands.COMMANDS.get(player_command, commands.wrong_command)()


if __name__ == "__main__":
    main()
