"""Functions used to handle enemy combat."""

import config_files.cfg as cfg
from . import command_getters as cmds
from .description_functions import stats
from classes.errors import InvalidEnemyError

COMBAT_MOVES = {"attack", "use"}
"""Commands which end the player's turn."""


def combat() -> None:
    """Initiate combat.

    Print round counters, player ATK/DEF, player/enemy HP values,
    and prompt for player command input until either side is defeated.
    """
    print(cfg.current_room.combat_msg)
    cfg.combat_round = cfg.combat_round if cfg.combat_round else 1
    while cfg.player.is_alive and cfg.current_room.enemies:
        print(f"COMBAT: ROUND {cfg.combat_round}")
        stats()
        enemies()
        player_turn = True
        while player_turn:
            try:
                cmd = cmds.get_combat_command()
            except Exception as e:
                print(e)
            else:
                ret_val = cmds.COMBAT_COMMANDS[cmd]()
                if not cfg.game_on:
                    return
                if cmd in COMBAT_MOVES and not isinstance(ret_val, Exception):
                    # end turn only if the player made a combat move
                    # and no exception occured
                    player_turn = False
        for enemy in cfg.current_room.enemies.values():
            print(f"The {enemy.name} attacks!")
            print(cfg.player.take_dmg(enemy.atk))
        print()
        cfg.combat_round += 1
    if cfg.player.is_alive:
        print("You won!")
        cfg.combat_round = None
    return


def enemies() -> str:
    """Print and return a list of enemy names and HP values."""
    str_list = ["\nEnemies:"]
    for enemy in cfg.current_room.enemies.values():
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
    if enemy_name not in cfg.current_room.enemy_names:
        raise InvalidEnemyError
    return enemy_name


def attack() -> None | Exception:
    """Deal player ATK damage to the enemy.

    Prompt input to select the enemy if there are multiple enemies.
    Remove the enemy from the enemy dict if they die.
    Print and return an exception object if an exception occurs.
    """
    if len(cfg.current_room.enemies) == 1:
        enemy_name = cfg.current_room.enemy_names[0]
    else:
        try:
            enemy_name = get_attack_input()
        except Exception as e:
            print(e)
            return e
    enemy = cfg.current_room.enemies[enemy_name]
    print(enemy.take_dmg(cfg.player.atk))
    use_msg = cfg.player.use_weapon()
    if use_msg is not None:
        print(use_msg)
    if enemy.is_dead:
        cfg.current_room.remove_enemy(enemy_name)
    return
