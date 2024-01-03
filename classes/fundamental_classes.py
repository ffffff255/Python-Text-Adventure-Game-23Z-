"""Superclasses for the game's objects.

Unintended to be used directly in the game.
"""


class NamedObject:
    """Object that has a name."""

    def __init__(self, name: str) -> None:
        self._name = name
        return

    @property
    def name(self) -> str:
        return self._name


class MayHaveLimitedUses:
    """Object that may have a limited amount of uses."""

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
        if self._n_uses is None:
            return False
        return self._n_uses < 1

    @property
    def depleted_msg(self) -> str | None:
        """String printed when the object loses its last use.

        None value hides the message from the player.
        Default message overridden by the Weapon and Armour subclasses.
        """
        DEFAULT_DEPLETED_MSG = "No more uses left."
        if self._depleted_msg == "":
            return DEFAULT_DEPLETED_MSG
        return self._depleted_msg


class MayRequireItems:
    """Object that may require some items to open/interact with it."""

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
        """String printed when the player doesn't have the req items."""
        return self._no_req_item_msg

    @property
    def is_locked(self) -> bool:
        return len(self._req_item_names) > 0

    def unlock(self) -> None:
        """Remove item requirement.

        Used when the player moves through/searches/interacts with the object
        with the required items.
        """
        self._req_item_names = []
        return
