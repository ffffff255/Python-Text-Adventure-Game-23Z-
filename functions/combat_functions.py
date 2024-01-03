"""Functions used to handle enemy combat."""

import config_files.cfg as cfg
from . import command_getters as cmds
from .description_functions import stats
from classes.errors import InvalidEnemyError

COMBAT_MOVES = {"attack", "use"}
"""Commands which end the player's turn."""


def combat() -> str:
    """Initiate combat.

    Print round counters, player ATK/DEF, player/enemy HP values,
    and prompt for player command input until either side is defeated.
    Return combat log as a string.
    """
    combat_log = []
    combat_entry_msg = cfg.current_room.combat_msg
    if combat_entry_msg is not None:
        print(combat_entry_msg)
        combat_log.append(combat_entry_msg)

    cfg.combat_round = cfg.combat_round if cfg.combat_round else 1

    while cfg.player.is_alive and cfg.current_room.enemies:
        combat_round_msg = f"COMBAT: ROUND {cfg.combat_round}"
        print(combat_round_msg)
        combat_log.append(combat_round_msg)

        stats_msg = stats()
        combat_log.append(stats_msg)
        enemies_msg = enemies()
        combat_log.append(enemies_msg)

        player_turn = True
        while player_turn:
            try:
                cmd = cmds.get_combat_command()
            except Exception as e:
                print(e)
            else:
                ret_val = cmds.COMBAT_COMMANDS[cmd]()
                if not cfg.game_on:
                    combat_log_str = "\n".join(combat_log)
                    return combat_log_str
                if cmd in COMBAT_MOVES and not isinstance(ret_val, Exception):
                    # end turn only if the player made a combat move
                    # and no exception occured
                    combat_log.append(ret_val)
                    player_turn = False

        for enemy in cfg.current_room.enemies.values():
            attack_msg = f"The {enemy.name} attacks!"
            print(attack_msg)
            combat_log.append(attack_msg)

            damage_msg = cfg.player.take_dmg(enemy.atk)
            print(damage_msg)
            combat_log.append(damage_msg)

        print()
        combat_log.append("")
        cfg.combat_round += 1

    if cfg.player.is_alive:
        VICTORY_MSG = "You won!"
        print(VICTORY_MSG)
        combat_log.append(VICTORY_MSG)
        cfg.combat_round = None

    combat_log_str = "\n".join(combat_log)
    return combat_log_str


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


def attack() -> str | Exception:
    """Deal player ATK damage to the enemy.

    Prompt input to select the enemy if there are multiple enemies.
    Remove the enemy from the enemy dict if they die.
    Print and return messages signaling the attack's consequences.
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
    str_list = [enemy.take_dmg(cfg.player.atk)]
    use_msg = cfg.player.use_weapon()
    if use_msg is not None:
        str_list.append(use_msg)
    if enemy.is_dead:
        cfg.current_room.remove_enemy(enemy_name)
    message = "\n".join(str_list)
    print(message)
    return message
