"""Superclasses for the game's objects.

Unintended to be used directly in the game.
"""


class NamedObject:
    """Object that has a name.

    Args:
        name: Name of the object.
    """

    def __init__(self, name: str) -> None:
        self._name = name
        return

    @property
    def name(self) -> str:
        return self._name


class MayHaveLimitedUses:
    """Object that may have a limited amount of uses.

    Args:
        n_uses: Amount of remaining uses. None value means unlimited uses.
        depleted_msg: Message describing the object's depletion.
            Defaults to an empty string, which means the default message
            will be used instead ("No more uses left.").
            None value hides the message from the player.
    """

    def __init__(
        self, n_uses: int | None = None, depleted_msg: str | None = ""
    ) -> None:
        self._n_uses = n_uses
        self._depleted_msg = depleted_msg
        return

    @property
    def has_limited_uses(self) -> bool:
        return self._n_uses is not None

    @property
    def n_uses(self) -> int | None:
        """Amount of remaining uses. None value means unlimited uses."""
        return self._n_uses

    def use(self) -> None:
        """Reduce remaining uses by 1.

        Overridden by the Item class, its subclasses
        and the Interaction class.
        """
        if self.has_limited_uses:
            self._n_uses -= 1
        return

    @property
    def is_depleted(self) -> bool:
        """Bool indicating if the object has remaining uses.

        Always False for objects with unlimited uses.
        """
        if self._n_uses is None:
            return False
        return self._n_uses < 1

    @property
    def depleted_msg(self) -> str | None:
        """String describing the object's depletion.

        None value hides the message from the player.
        Default message overridden by subclasses.
        """
        DEFAULT_DEPLETED_MSG = "No more uses left."
        if self._depleted_msg == "":
            return DEFAULT_DEPLETED_MSG
        return self._depleted_msg


class MayRequireItems:
    """Object that may require some items to interact with it.

    Args:
        req_item_name: List of items required to interact with the object.
            Defaults to an empty list.
        no_req_item_msg: Message to be shown when the player tries to interact
            with the object without the required items.
            Defaults to an empty string, which means the default error message
            of MissingReqItemError will be used instead
            ("\\nYou don't have the required item!").
    """

    def __init__(
        self,
        req_item_names: list[str] = None,
        no_req_item_msg: str = "",
    ) -> None:
        self._req_item_names = req_item_names if req_item_names else []
        self._no_req_item_msg = no_req_item_msg
        return

    @property
    def req_item_names(self) -> list[str]:
        return self._req_item_names

    @property
    def no_req_item_msg(self) -> str:
        """String to be shown when the player doesn't have the req items."""
        return self._no_req_item_msg

    @property
    def is_locked(self) -> bool:
        return len(self._req_item_names) > 0

    def unlock(self) -> None:
        """Remove item requirement.

        Used when the player moves through or searches the object
        with the required items.
        """
        self._req_item_names = []
        return
