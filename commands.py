"""Functions used to execute player commands."""

from json import dump
from copy import deepcopy
import config
from classes.fundamental_classes import MayRequireItems
from classes.dungeon_content_classes import (
    Connection,
    Container,
    Interaction,
    ExitRoom,
)
from classes.item_classes import Item, Weapon, Armour, HealingItem
import classes.errors as errors


def get_player_command() -> str:
    """Return command inputted by the player.

    Raise InvalidCommandError if the command isn't included
    in the game's set of out-of-combat commands.
    Called outside of combat, while the game is on.
    """
    player_command = input("\nWhat do you do?\n")
    if player_command not in COMMANDS:
        raise errors.InvalidCommandError
    return player_command


def get_combat_command() -> str:
    """Return command inputted by the player.

    Raise InvalidCommandError if the command isn't included
    in the game's set of combat commands.
    Called during combat.
    """
    combat_command = input("\nYour turn, what do you do?\n")
    if combat_command not in COMBAT_COMMANDS:
        raise errors.InvalidCommandError
    return combat_command


def look_around() -> str:
    """Print and return the description of the current room."""
    message = config.current_room.total_decription
    print(message)
    return message


def get_pick_up_input() -> Item:
    """Return loose item inputted by the player.

    Raise InvalidLooseItemError if the inputted name
    doesn't match the current room's item names.
    """
    item_name = input("Which item would you like to pick up?\n")
    if item_name not in config.current_room.item_names:
        raise errors.InvalidLooseItemError
    return config.current_room.items[item_name]


def pick_up() -> None | Exception:
    """Prompt input and pick up the chosen Item object.

    Add the object to the player's inventory, if it's in the current room.
    Print and return an exception object if an exception occurs.
    """
    try:
        item = get_pick_up_input()
    except Exception as e:
        print(e)
        return e
    config.player.add_to_inv(item)
    config.current_room.remove_item(item.name)
    print(f"\nYou picked up the {item.name}!")
    if item.item_desc is not None:
        print(item.item_desc)


def get_inspect_input() -> str:
    """Return description of item inputted by the player."""
    if not config.player.inv:
        raise errors.EmptyInventoryError
    item_name = input("Which item would you like to inspect?\n")
    if item_name not in config.player.inv_item_names:
        raise errors.InvalidInvItemError
    item = config.player.get_inv_item(item_name)
    if item.item_desc is None:
        raise errors.NoItemDescriptionError
    return item.item_desc


def inspect() -> None | Exception:
    """Prompt input and inspect the chosen Item object.

    Print the object's description, if it has one
    and if it's in the player's inventory.
    Print and return an exception object if an exception occurs.
    """
    try:
        item_desc = get_inspect_input()
    except Exception as e:
        print(e)
        return e
    print(item_desc)


def check_req_items(obj: MayRequireItems) -> None:
    """Check if the player is able to fulfill the object's item requirements.

    Create a copy of the player for the check so that the player
    doesn't lose their limited use items after a failed check.
    Raise MissingKeyItemError if the object is locked
    and the player doesn't have the required items.
    """
    req_item_names = obj.req_item_names
    player_copy = deepcopy(config.player)
    for item_name in req_item_names:
        if item_name not in player_copy.inv_item_names:
            raise errors.MissingKeyItemError(obj.no_req_item_msg)
        item = player_copy.get_inv_item(item_name)
        if item.has_limited_uses:
            item.use()
            if item.is_depleted:
                player_copy.remove_from_inv(item)


def unlock_if_locked(obj: MayRequireItems) -> None:
    """Unlock a MayRequireItems object if it's locked.

    Use consumable required items and print messages signaling their usage.
    """
    if obj.is_locked:
        for item_name in obj.req_item_names:
            item = config.player.get_inv_item(item_name)
            if item.has_limited_uses:
                print(f"({item.use()})")
                if item.is_depleted:
                    print(f"({item.depleted_msg})")
                    config.player.remove_from_inv(item)
                else:
                    print(f"(Remaining uses: {item.n_uses})")
        obj.unlock()


def get_search_input() -> Container:
    """Return container inputted by the player and its key item name.

    Raise InvalidContainerError if the inputted name
    doesn't match the current room's container names.
    Raise EmptyContainerError if the chosen container
    is empty.
    """
    container_name = input("What would you like to search?\n")
    if container_name not in config.current_room.container_names:
        raise errors.InvalidContainerError
    container = config.current_room.containers[container_name]
    if container.is_empty:
        raise errors.EmptyContainerError
    return container


def search() -> None | Exception:
    """Prompt input and search the chosen container object.

    Move the object's contents to the player's inventory,
    if the object is inside the current room and isn't empty.
    Print and return an exception object if an exception occurs.
    """
    try:
        container = get_search_input()
        check_req_items(container)
    except Exception as e:
        print(e)
        return e
    unlock_if_locked(container)
    print(container.search_msg)
    for item in container.contents:
        config.player.add_to_inv(item)
    container.empty()


def get_interact_input() -> Interaction:
    """Return interaction inputted by the player.

    Raise InvalidInteractionError if the inputted name
    doesn't match the current room's interaction names.
    Raise DepletedInteractionError if the chosen interaction
    is depleted.
    """
    interaction_name = input("What would you like to interact with?\n")
    if interaction_name not in config.current_room.interaction_names:
        raise errors.InvalidInteractionError
    interaction = config.current_room.interactions[interaction_name]
    if interaction.is_depleted:
        raise errors.DepletedInteractionError(interaction.depleted_msg)
    return interaction


def interact() -> None | Exception:
    """Prompt input and interact with the chosen interaction object.

    Reduce the object's uses and grant the player the interaction reward,
    if the object is inside the current room and still has some uses left.
    """
    try:
        interaction = get_interact_input()
        check_req_items(interaction)
    except Exception as e:
        print(e)
        return e
    unlock_if_locked(interaction)
    for item in interaction.reward:
        config.player.add_to_inv(item)
    print(interaction.use())


def show_inventory() -> str:
    """Print and return the player's inventory, except hidden items."""
    str_list = ["\nYour items:"]
    i = 0
    for item in config.player.inv:
        if item.name[0] != "_":
            if i in {
                config.player.weapon_index,
                config.player.armour_index,
            }:
                str_list.append(f"{item.inv_name} [Equipped]")
            else:
                str_list.append(f"{item.inv_name}")
        i += 1
    if len(str_list) == 1:
        message = "\nYou don't have anything."
        print(message)
        return message
    message = "\n".join(str_list)
    print(message)
    return message


def get_equip_input() -> tuple[Item, int]:
    """Return item inputted by the player and its index in the inventory.

    Raise EmptyInventoryError if the player has an empty inventory.
    Raise InvalidInvItemError if the inputted name doesn't match
    the player's inventory's item names.
    Raise ItemNotEquippableError if the chosen item isn't equippable.
    """
    if not config.player.inv:
        raise errors.EmptyInventoryError
    item_name = input("Which item would you like to equip?\n")
    if item_name not in config.player.inv_item_names:
        raise errors.InvalidInvItemError
    item, item_index = config.player.get_inv_item(item_name, True)
    if not isinstance(item, (Weapon, Armour)):
        raise errors.ItemNotEquippableError
    return item, item_index


def equip() -> None | Exception:
    """Prompt input and equip the chosen item, if it's in the inventory.

    Print and return an exception object if an exception occurs.
    """
    try:
        item, item_index = get_equip_input()
    except Exception as e:
        print(e)
        return e
    match item:
        case Weapon():
            config.player.weapon_index = item_index
            print(f"\nYou equipped the {item.name} as a weapon!")
        case Armour():
            config.player.armour_index = item_index
            print(f"\nYou equipped the {item.name} as armour!")


def unequip_weapon() -> None:
    config.player.weapon_index = None
    print("\nYou unequipped your weapon!")


def unequip_armour() -> None:
    config.player.armour_index = None
    print("\nYou unequipped your armour!")


def get_unequip_input() -> str:
    """Return type of item to be unequipped, inputted by the player.

    Raise InvalidUnequipInputError if the inputted type
    is neither "weapon" nor "armour".
    """
    item_type = input("Unequip weapon or armour?\n")
    if item_type not in {"weapon", "armour"}:
        raise errors.InvalidUnequipInputError
    return item_type


def check_equipped_items() -> tuple[bool, bool]:
    """Check what kinds of items the player has equipped.

    Raise NoEquippedItemsError if the player has no equipped items.
    """
    equipment_status = config.player.equipment_status
    if equipment_status == (False, False):
        raise errors.NoEquippedItemsError
    return equipment_status


def unequip() -> None | Exception:
    """Prompt input and unequip chosen item.

    If the player only has one item type equipped
    (only weapon or only armour), unequip that.
    Print and return an exception object if an exception occurs.
    """
    try:
        equipment_status = check_equipped_items()
        match equipment_status:
            case (True, False):
                unequip_weapon()
            case (False, True):
                unequip_armour()
            case (True, True):
                item_type = get_unequip_input()
                match item_type:
                    case "weapon":
                        unequip_weapon()
                    case "armour":
                        unequip_armour()
    except Exception as e:
        print(e)
        return e


def move_to_room(room_name: str) -> str:
    """Set the current room to the room with the given name.

    Print (and return) the new room's entry message.
    Initiate combat if there are enemies in the new room.
    """
    config.current_room = config.room_set[room_name]
    if isinstance(config.current_room, ExitRoom):
        config.game_on = None
        message = config.current_room.end_msg
        print(message)
        return message
    message = config.current_room.entry_msg
    print(message)
    if config.current_room.enemies:
        combat()
    return message


def get_move_input() -> Connection:
    """Return connection inputted by the player and its req item names.

    Raise InvalidDirectionError if the input doesn't match
    the current room's connection names.
    """
    direction = input("Where would you like to go?\n")
    if direction not in config.current_room.connection_names:
        raise errors.InvalidDirectionError
    return config.current_room.connections[direction]


def move() -> None | Exception:
    """Prompt input and move the player to another room.

    Set the current room to the chosen connection's next room,
    if the player has the required item or the connection is unlocked.
    Print and return an exception object if an exception occurs.
    """
    try:
        connection = get_move_input()
        check_req_items(connection)
    except Exception as e:
        print(e)
        return e
    unlock_if_locked(connection)
    config.current_room.mark_as_explored()
    move_to_room(connection.next_room_name)


def stats() -> str:
    """Print and return player HP, ATK, DEF and equipped items."""
    str_list = [f"\nYour health: {config.player.hp}/{config.player.max_hp}HP"]
    if config.player.has_weapon:
        weapon_str = f"Your weapon: {config.player.weapon.name} "
    else:
        weapon_str = "You are unarmed. "
    atk_str = f"({config.player.atk} ATK)"
    str_list.append(weapon_str + atk_str)
    if config.player.has_armour:
        armour_str = f"Your armour: {config.player.armour.name} "
    else:
        armour_str = "You are unarmoured. "
    def_str = f"({config.player.defence} DEF)"
    str_list.append(armour_str + def_str)
    message = "\n".join(str_list)
    print(message)
    return message


def get_use_item_input() -> HealingItem:
    """Return consumable item inputted by the player.

    Raise EmptyInventoryError if the player's inventory is empty.
    Raise InvalidInvItemError if the inputted name doesn't match
    the player's inventory's item names.
    Raise ItemNotConsumableError if the inputted item
    isn't consumable.
    Remove item from inventory and raise DepletedConsumableError
    if the item is depleted.
    """
    if not config.player.inv:
        raise errors.EmptyInventoryError
    item_name = input("Which item would you like to use?\n")
    if item_name not in config.player.inv_item_names:
        raise errors.InvalidInvItemError
    item = config.player.get_inv_item(item_name)
    if not isinstance(item, HealingItem):
        raise errors.ItemNotConsumableError
    if item.is_depleted:
        config.player.remove_from_inv(item)
        raise errors.DepletedConsumableError
    return item


def use_item() -> None | Exception:
    """Prompt input and use the chosen item to heal the player.

    Reduce the item's uses and heal the player
    with the item's heal value, if the item is in the inventory.
    Remove the item from the inventory if it's depleted.
    """
    try:
        item = get_use_item_input()
    except Exception as e:
        print(e)
        return e
    prev_hp = config.player.hp
    config.player.heal(item.heal_val)
    hp_diff = config.player.hp - prev_hp
    print(item.use())
    print(f"You regained {hp_diff} HP!")
    if item.is_depleted:
        print(item.depleted_msg)
        config.player.remove_from_inv(item)
    else:
        print(f"Remaining uses: {item.n_uses}")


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


def combat() -> None | int:
    """Initiate combat.

    Print round counters, player ATK/DEF, player/enemy HP values,
    and prompt for player command input until either side is defeated.
    Return None if combat ended, round number if it was interrupted
    by the player's exit command.
    """
    print(config.current_room.combat_msg)
    global combat_round
    combat_round = config.combat_round if config.combat_round else 1
    while config.player.is_alive and config.current_room.enemies:
        print(f"COMBAT: ROUND {combat_round}")
        stats()
        enemies()
        player_turn = True
        while player_turn:
            try:
                cmd = get_combat_command()
            except Exception as e:
                print(e)
            else:
                ret_val = COMBAT_COMMANDS.get(cmd)()
                if not config.game_on:
                    return
                if cmd in COMBAT_MOVES and not isinstance(ret_val, Exception):
                    player_turn = False
        for enemy in config.current_room.enemies.values():
            print(f"The {enemy.name} attacks!")
            print(config.player.take_dmg(enemy.atk))
        print()
        combat_round += 1
    if config.player.is_alive:
        print("You won!")
        combat_round = None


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
        raise errors.InvalidEnemyError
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


def save_game() -> None:
    global combat_round
    try:
        combat_round
    except NameError:
        combat_round = None
    with open("save_file.json", "w") as fh:
        game_state = {
            "player": config.player,
            "start room name": config.current_room.name,
            "combat round": combat_round,
            "room set": config.room_set,
        }
        dump(game_state, fh, default=vars)


def exit_the_game() -> None:
    config.game_on = False


COMMANDS = {
    "look around": look_around,
    "pick up": pick_up,
    "inspect": inspect,
    "search": search,
    "interact": interact,
    "inventory": show_inventory,
    "equip": equip,
    "unequip": unequip,
    "move": move,
    "stats": stats,
    "use": use_item,
    "help": help,
    "save": save_game,
    "exit": exit_the_game,
}
"""Commands usable outside of combat."""

COMBAT_COMMANDS = {
    "enemies": enemies,
    "attack": attack,
    "inventory": show_inventory,
    "stats": stats,
    "use": use_item,
    "equip": equip,
    "unequip": unequip,
    "help": combat_help,
    "save": save_game,
    "exit": exit_the_game,
}
"""Commands usable in combat."""

COMBAT_MOVES = {"attack", "use"}
"""Commands which end the player's turn."""
