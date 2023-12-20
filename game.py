import rooms
import commands
from classes import Player


def wrong_command() -> None:
    print(
        "\nThis command does not exist, type 'help' for the list of commands\n"
    )


current_room_name = "dungeon cell"
current_room = rooms.room_set[current_room_name]
player = Player()


def main() -> None:
    print(rooms.room_set[current_room_name].introduction)
    while player.is_alive:
        player_command = input("wdyd?\n")
        if player_command == "exit the game":
            return None
        commands.command_set.get(player_command, wrong_command)()


if __name__ == "__main__":
    main()
