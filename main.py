game_on = True

current_room_description = """
The room is most likely a dungeon cell. There is:
a bed, which you woke up on,
a rusty, metal door in front of you,
and a pair of handcuffs in the corner.
"""


def exit_the_game():
    global game_on
    game_on = False


def move():
    direction = input("Where would you like to go?\n")
    print(f"ok u went {direction}")


def attack():
    enemy = input("Which enemy would you like to attack?\n")
    print(f"ok u pwn'd {enemy}")


def look_around():
    print(current_room_description)


def pick_up():
    item = input("Which item would you like to pick up?\n")
    print(f"ok u picked up {item}")


def search():
    thing = input("What would you like to search?\n")
    print(f"ok u searched {thing}")


def interact():
    thing = input("What would you like to interact with?\n")
    print(f"ok u interacted with {thing}")


def help():
    print("\nCommand list:")
    for command in commands:
        print(command)
    print("")


commands = {
    "move": move,
    "attack": attack,
    "look around": look_around,
    "pick up": pick_up,
    "exit the game": exit_the_game,
    "search": search,
    "interact": interact,
    "help": help,
}


def wrong_command():
    print(
        "\nThis command does not exist, type 'help' for the list of commands\n"
    )


INTRODUCTION = """
You wake up in a cold, dark room. A thin beam of moonlight shines through
a tiny, barred window, giving you just enough light to see anything.
"""


def game():
    print(INTRODUCTION)
    while game_on:
        player_command = input("wdyd?\n")
        commands.get(player_command, wrong_command)()


game()
