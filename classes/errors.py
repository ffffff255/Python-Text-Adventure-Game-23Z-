"""The game's error classes."""


class InvalidCommandError(Exception):
    """Raised when the player inputs an invalid command.

    Occurs if the command inputted by the player
    isn't included in the game's command set.
    """

    DEFAULT_MSG = (
        "\nThis command does not exist, type 'help' for the list of commands."
    )

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidDirectionError(Exception):
    """Raised when the player inputs an invalid direction.

    May occur during the "move" command if the inputted
    direction doesn't match the list of connection names
    within the current room.
    """

    DEFAULT_MSG = "\nInvalid direction!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class MissingReqItemError(Exception):
    """Raised when the player doesn't have a required item.

    May occur during interactions with objects that require items.
    """

    DEFAULT_MSG = "\nYou don't have the required item!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidEnemyError(Exception):
    """Raised when the player inputs an invalid enemy name.

    May occur during combat.
    """

    DEFAULT_MSG = "\nInvalid enemy name!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidLooseItemError(Exception):
    """Raised when the player inputs an invalid loose item name.

    May occur during the "pick up" command if the inputted
    item name doesn't match the list of item names
    within the current room.
    """

    DEFAULT_MSG = "\nThere is no such item!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidContainerError(Exception):
    """Raised when the player inputs an invalid container name.

    May occur during the "search" command if the inputted
    container name doesn't match the list of container names
    within the current room.
    """

    DEFAULT_MSG = "\nInvalid target!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class EmptyContainerError(Exception):
    """Raised when the player tries to search an empty container."""

    DEFAULT_MSG = "\nYou find nothing useful."

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidInteractionError(Exception):
    """Raised when the player inputs an invalid interaction.

    May occur during the "interact" command if the inputted
    interaction name doesn't match the list of interaction names
    within the current room.
    """

    DEFAULT_MSG = "\nInvalid target!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class DepletedInteractionError(Exception):
    """Raised when the player tries to interact with a depleted interaction."""

    def __init__(self, msg: str) -> None:
        super().__init__(msg)
        return


class EmptyInventoryError(Exception):
    """Raised when the player tries to use/equip when they don't have anything.

    May occur during the "use" or "equip" commands
    if the player's inventory is empty.
    """

    DEFAULT_MSG = "\nYou don't have anything!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidInvItemError(Exception):
    """Raised when the player tries to use/equip an invalid item.

    May occur during the "use" or "equip" commands if the inputted
    item name doesn't match the list of item names
    in the player's inventory.
    """

    DEFAULT_MSG = "\nYou don't have the chosen item!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class ItemNotHealingItemError(Exception):
    """Raised when the player tries using an item that isn't a healing item."""

    DEFAULT_MSG = "\nYou cannot use that item!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class ItemNotEquippableError(Exception):
    """Raised when the player tries to equip a non-equippable item."""

    DEFAULT_MSG = "\nThe chosen item is not equippable!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class InvalidUnequipInputError(Exception):
    """Raised when the player tries to unequip an invalid item type.

    May occur during the "unequip" command if the player has
    both a weapon and armour but inputs neither "weapon" nor "armour".
    """

    DEFAULT_MSG = "\nInvalid input!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class NoEquippedItemsError(Exception):
    """Raised when the player has nothing equipped and tries to unequip."""

    DEFAULT_MSG = "\nYou don't have anything equipped!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class DepletedConsumableError(Exception):
    """Raised when the player tries to use a depleted consumable item.

    Something unusual must have happened for that error to occur,
    most likely setting the item's uses below 1 in the room config.
    """

    DEFAULT_MSG = "\nThe chosen item has no more uses left!"

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return


class NoItemDescriptionError(Exception):
    """Raised when the player tries to inspect an item without an item_desc."""

    DEFAULT_MSG = "\nNo description."

    def __init__(self, msg: str = DEFAULT_MSG) -> None:
        super().__init__(msg)
        return
