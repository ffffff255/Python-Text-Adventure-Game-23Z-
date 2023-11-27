from rooms import room_set
from commands import command_set

current_room_name = "dungeon cell"


def wrong_command() -> None:
    print(
        "\nThis command does not exist, type 'help' for the list of commands\n"
    )


def main() -> None:
    print(room_set[current_room_name].introduction())
    while True:
        player_command = input("wdyd?\n")
        if player_command == "exit the game":
            return None
        command_set.get(player_command, wrong_command)()


if __name__ == "__main__":
    main()
