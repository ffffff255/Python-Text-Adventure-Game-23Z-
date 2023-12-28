"""Main game file."""

import commands
import config


def main() -> None:
    print(config.current_room.entry_msg)
    while config.player.is_alive and config.game_on:
        player_command = input("What do you do?\n")
        commands.COMMANDS.get(player_command, commands.wrong_command)()


if __name__ == "__main__":
    main()
