"""Functions used to handle enemy combat."""

import config
from . import command_getters as cmds
from .description_functions import stats
from classes.errors import InvalidEnemyError

COMBAT_MOVES = {"attack", "use"}
"""Commands which end the player's turn."""


def combat() -> None | int:
    """Initiate combat.

    Print round counters, player ATK/DEF, player/enemy HP values,
    and prompt for player command input until either side is defeated.
    """
    print(config.current_room.combat_msg)
    config.combat_round = config.combat_round if config.combat_round else 1
    while config.player.is_alive and config.current_room.enemies:
        print(f"COMBAT: ROUND {config.combat_round}")
        stats()
        enemies()
        player_turn = True
        while player_turn:
            try:
                cmd = cmds.get_combat_command()
            except Exception as e:
                print(e)
            else:
                ret_val = cmds.COMBAT_COMMANDS.get(cmd)()
                if not config.game_on:
                    return
                if cmd in COMBAT_MOVES and not isinstance(ret_val, Exception):
                    player_turn = False
        for enemy in config.current_room.enemies.values():
            print(f"The {enemy.name} attacks!")
            print(config.player.take_dmg(enemy.atk))
        print()
        config.combat_round += 1
    if config.player.is_alive:
        print("You won!")
        config.combat_round = None
    return


def enemies() -> str:
    """Print and return a list of enemy names and HP values."""
    str_list = ["\nEnemies:"]
    for enemy in config.current_room.enemies.values():
        str_list.append(f"- {enemy.name} ({enemy.hp}/{enemy.max_hp} HP)")
    message = "\n".join(str_list)
    print(message)
    return message


def get_attack_input() -> str:
    """Return enemy name inputted by the player.

    Raise InvalidEnemyError if the enemy name
    doesn't match the current room's enemy names.
    """
    enemy_name = input("Which enemy would you like to attack?\n")
    if enemy_name not in config.current_room.enemy_names:
        raise InvalidEnemyError
    return enemy_name


def attack() -> None | Exception:
    """Deal player ATK damage to the enemy.

    Prompt input to select the enemy if there are multiple enemies.
    Remove the enemy from the enemy dict if they die.
    Print and return an exception object if an exception occurs.
    """
    if len(config.current_room.enemies) == 1:
        enemy_name = config.current_room.enemy_names[0]
    else:
        try:
            enemy_name = get_attack_input()
        except Exception as e:
            print(e)
            return e
    enemy = config.current_room.enemies[enemy_name]
    print(enemy.take_dmg(config.player.atk))
    if enemy.is_dead:
        config.current_room.remove_enemy(enemy_name)
    return
