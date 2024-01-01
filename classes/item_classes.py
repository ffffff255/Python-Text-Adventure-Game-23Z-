"""Classes for items that the player can carry in their inventory."""

from .fundamental_classes import NamedObject, MayHaveLimitedUses


class Item(NamedObject, MayHaveLimitedUses):
    """Object that can be added to the player's inventory."""

    def __init__(
        self,
        name: str,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_msg: str | None = None,
        depleted_msg: str | None = None,
    ) -> None:
        self._type = "Item"
        NamedObject.__init__(self, name)
        self._item_desc = item_desc
        self._placement_desc = placement_desc
        MayHaveLimitedUses.__init__(self, n_uses, depleted_msg)
        self._use_msg = use_msg
        return

    def use(self) -> str:
        """Reduce remaining uses by 1 and return a use message.

        Default message overridden by the Weapon and Armour classes.
        """
        DEFAULT_USE_MSG = f"Used the {self._name}."
        self._n_uses -= 1
        if self._use_msg is None:
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def n_uses_str(self) -> str:
        return f"{self._n_uses} use{'' if self._n_uses == 1 else 's'}"

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name and stats.
        """
        str_list = [f"- {self._name}"]
        if self.has_limited_uses:
            str_list.append(f" ({self.n_uses_str})")
        return "".join(str_list)

    @property
    def item_desc(self) -> str | None:
        """Item description, providing non-mechanical information.

        Displayed on pick up and after inspection.
        """
        return self._item_desc

    @property
    def placement_desc(self) -> str | None:
        """Description of the item's placement in a room.

        Only used if the item is placed loosely in a room.
        """
        return self._placement_desc


class Weapon(Item):
    """Item that can be equipped to increase attack power."""

    DEFAULT_DEPLETED_MSG = "Your weapon's broken."

    def __init__(
        self,
        name: str,
        atk: int | None,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_msg: str | None = None,
        depleted_msg: str | None = None,
    ) -> None:
        self._type = "Weapon"
        self._atk = atk
        super().__init__(
            name, item_desc, placement_desc, n_uses, use_msg, depleted_msg
        )
        self._type = "Weapon"
        return

    @property
    def atk(self) -> int | None:
        """Amount of damage dealt to enemy upon attack.

        The weapon instakills if the value is None.
        """
        return self._atk

    def use(self) -> str:
        """Reduce remaining uses by 1 and return a use message."""
        DEFAULT_USE_MSG = f"Your {self._name} lost 1 durability."
        self._n_uses -= 1
        if self._use_msg is None:
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def n_uses_str(self) -> str:
        return f"{self._n_uses} durability"

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type, ATK value and (potentially) amount of uses.
        """
        str_list = [f"- {self._name} (Weapon: {self._atk} ATK"]
        if self.has_limited_uses:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)


class Armour(Item):
    """Item that can be equipped to increase defence."""

    DEFAULT_DEPLETED_MSG = "Your armour's broken."

    def __init__(
        self,
        name: str,
        defence: int | None,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_msg: str | None = None,
        depleted_msg: str | None = None,
    ) -> None:
        self._type = "Armour"
        self._defence = defence
        super().__init__(
            name, item_desc, placement_desc, n_uses, use_msg, depleted_msg
        )
        self._type = "Armour"
        return

    @property
    def defence(self) -> int | None:
        """Reduces damage taken by a flat value.

        The armour provides invulnerability if the value is None.
        """
        return self._defence

    def use(self) -> str:
        """Reduce remaining uses by 1 and return a use message."""
        DEFAULT_USE_MSG = f"Your {self._name} lost 1 durability."
        self._n_uses -= 1
        if self._use_msg is None:
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def n_uses_str(self) -> str:
        return f"{self._n_uses} durability"

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type, DEF value and (potentially) amount of uses.
        """
        str_list = [f"- {self._name} (Armour: {self._defence} DEF"]
        if self.has_limited_uses:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)


class HealingItem(Item):
    """Item that can be used to restore HP.

    Default n_uses is 1 (overrides Item's default None).
    """

    def __init__(
        self,
        name: str,
        heal_val: int | None,
        n_uses: int | None = 1,
        use_msg: str | None = None,
        depleted_msg: str | None = None,
        item_desc: str | None = None,
        placement_desc: str | None = None,
    ) -> None:
        self._type = "HealingItem"
        self._heal_val = heal_val
        super().__init__(
            name, item_desc, placement_desc, n_uses, use_msg, depleted_msg
        )
        self._type = "HealingItem"
        return

    @property
    def heal_val(self) -> int | None:
        """Heal value. Item heals to full HP if the value is None."""
        return self._heal_val

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type, heal value and (potentially) amount of uses.
        """
        if self._heal_val:
            str_list = [f"- {self._name} (Healing Item: +{self._heal_val} HP"]
        else:
            str_list = [f"- {self._name} (Healing Item: Full Heal"]
        if self.has_limited_uses:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)
