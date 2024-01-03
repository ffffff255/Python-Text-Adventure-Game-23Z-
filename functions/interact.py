"""Functions used to execute the "interact" player command."""

from copy import deepcopy
import config_files.cfg as cfg
from .item_req_functions import check_req_items, unlock_if_locked
from classes.dungeon_content_classes import Interaction
from classes.errors import (
    InvalidInteractionError,
    DepletedInteractionError,
)


def get_interact_input() -> Interaction:
    """Return interaction inputted by the player.

    Raise InvalidInteractionError if the inputted name
    doesn't match the current room's interaction names.
    Raise DepletedInteractionError if the chosen interaction
    is depleted.
    """
    interaction_name = input("What would you like to interact with?\n")
    if interaction_name not in cfg.current_room.interaction_names:
        raise InvalidInteractionError
    interaction = cfg.current_room.interactions[interaction_name]
    if interaction.is_depleted:
        raise DepletedInteractionError(interaction.depleted_msg)
    return interaction


def interact() -> str | Exception:
    """Prompt input and interact with the chosen interaction object.

    Reduce the object's uses and grant the player the interaction reward,
    if the object is inside the current room and still has some uses left.
    Print and return a message signaling the interaction.
    copy.deepcopy prevents multiple references to the same object instance.
    """
    try:
        interaction = get_interact_input()
        check_req_items(interaction)
    except Exception as e:
        print(e)
        return e
    unlock_if_locked(interaction)
    for item in interaction.reward:
        cfg.player.add_to_inv(deepcopy(item))
    message = interaction.use()
    print(message)
    return message
