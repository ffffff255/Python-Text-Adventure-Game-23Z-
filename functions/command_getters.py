"""Functions used to get player commands.

Also includes the "help" functions and the game's command sets.
"""

from . import description_functions
from . import pick_up
from . import search
from . import interact
from . import equip_unequip
from . import move
from . import use_item
from . import save_exit_game
from . import combat_functions
from classes.errors import InvalidCommandError


def get_player_command() -> str:
    """Return command inputted by the player.

    Raise InvalidCommandError if the command isn't included
    in the game's set of out-of-combat commands.
    Called outside of combat, while the game is on.
    """
    player_command = input("\nWhat do you do?\n").strip()
    if player_command not in COMMANDS:
        raise InvalidCommandError
    return player_command


def get_combat_command() -> str:
    """Return command inputted by the player.

    Raise InvalidCommandError if the command isn't included
    in the game's set of combat commands.
    Called during combat.
    """
    combat_command = input("\nYour turn, what do you do?\n").strip()
    if combat_command not in COMBAT_COMMANDS:
        raise InvalidCommandError
    return combat_command


def help() -> str:
    """Print and return a list of commands usable outside of combat."""
    str_list = ["\nCommand list:"]
    for command in COMMANDS:
        str_list.append(f"- {command}")
    message = "\n".join(str_list)
    print(message)
    return message


def combat_help() -> str:
    """Print and return a list of commands usable in combat."""
    str_list = ["\nCombat command list:"]
    for command in COMBAT_COMMANDS:
        str_list.append(f"- {command}")
    message = "\n".join(str_list)
    print(message)
    return message


COMMANDS = {
    "look around": description_functions.look_around,
    "pick up": pick_up.pick_up,
    "inspect": description_functions.inspect,
    "search": search.search,
    "interact": interact.interact,
    "inventory": description_functions.show_inventory,
    "equip": equip_unequip.equip,
    "unequip": equip_unequip.unequip,
    "move": move.move,
    "stats": description_functions.stats,
    "use": use_item.use_item,
    "help": help,
    "save": save_exit_game.save_game,
    "exit": save_exit_game.exit_game,
}
"""Commands usable outside of combat."""

COMBAT_COMMANDS = {
    "enemies": combat_functions.enemies,
    "attack": combat_functions.attack,
    "inventory": description_functions.show_inventory,
    "stats": description_functions.stats,
    "use": use_item.use_item,
    "equip": equip_unequip.equip,
    "unequip": equip_unequip.unequip,
    "help": combat_help,
    "save": save_exit_game.save_game,
    "exit": save_exit_game.exit_game,
}
"""Commands usable in combat."""
