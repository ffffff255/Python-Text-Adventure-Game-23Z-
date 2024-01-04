"""Classes for items that the player can carry in their inventory."""

from .fundamental_classes import NamedObject, MayHaveLimitedUses


class Item(NamedObject, MayHaveLimitedUses):
    """Object that can be added to the player's inventory.

    Args:
        name: Name of the item.
        item_desc: Description of the item. Defaults to None, which means
            the item has no description and inspecting it will
            show the NoItemDescriptionError's error message
            ("\\nNo description.").
        placement_desc: Description of the item's loose placement in a room.
            Defaults to None, which means the item isn't placed in a room.
        n_uses: Amount of remaining uses of the item. Reduced by interacting
            with a MayRequireItems object that requires this item.
            None value means the item doesn't have limited uses.
        use_term: Term used to describe the item's remaining uses.
            Empty string causes the game to describe this information
            with only the number of remaining uses.
            None value causes this information to be hidden from the player.
        use_term_is_countable: Boolean indicating if the item's
            use term is countable. If true, causes the uses_str property
            to add an 's' to the use term if the item
            currently doesn't have a singular use.
        use_msg: Message describing the item's usage.
            Defaults to an empty string, which means the default use message
            will be used instead (f"Used the {self._name}"),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
        depleted_msg: Message describing the item's loss of all remaining uses.
            Defaults to an empty string, which means the default message
            will be used instead (f"No more {self.uses_str} left." or
            f"You lost the {self._name}." if the use term is an empty string),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
    """

    def __init__(
        self,
        name: str,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_term: str | None = "use",
        use_term_is_countable: bool = True,
        use_msg: str | None = "",
        depleted_msg: str | None = "",
    ) -> None:
        self._type = "Item"
        NamedObject.__init__(self, name)
        self._item_desc = item_desc
        self._placement_desc = placement_desc
        MayHaveLimitedUses.__init__(self, n_uses, depleted_msg)
        self._use_msg = use_msg
        self._use_term = use_term
        self._use_term_is_countable = use_term_is_countable
        return

    def use(self) -> str | None:
        """Reduce remaining uses by 1 and return a use message.

        None return value hides the message from the player.
        Default message overridden by the Weapon and Armour classes.
        """
        DEFAULT_USE_MSG = f"Used the {self._name}."
        if self.has_limited_uses:
            self._n_uses -= 1
        if self._use_msg == "":
            if self._use_term is None:
                return None
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def uses_str(self) -> str:
        """Describes the term used to display item uses.

        Alternative terms could be charges/durability/ammo, etc.
        """
        if self._n_uses != 1 and self._use_term_is_countable:
            countable_s = "s"
        else:
            countable_s = ""
        return f"{self._use_term}{countable_s}"

    @property
    def n_uses_str(self) -> str | None:
        """String displaying the amount of remaining uses.

        Intended to be used inside Item strings.
        Format: '[number] [use term]'
        If the use term is None, it means this info is meant to be hidden.
        If the use term is an empty string, only the number is returned.
        """
        if self._use_term is None:
            return None
        if self._use_term == "":
            return f"{self._n_uses}"
        return f"{self._n_uses} {self.uses_str}"

    @property
    def remaining_uses_str(self) -> str | None:
        """String displaying the amount of remaining uses.

        Intended to be used after reducing the amount of uses.
        Format: 'Remaining [use term]: [number]'
        if n_uses == 1: '1 remaining [use term].'
        If the use term is None, it means this info is meant to be hidden.
        If the use term is an empty string, format: 'Remaining: [number]'
        Value for 1 rem. use and empty use term string: '1 remaining.'
        """
        if self.has_limited_uses is False:
            return None
        if self._use_term is None:
            return None
        if self._use_term == "":
            if self._n_uses == 1:
                return "1 remaining."
            return f"Remaining: {self._n_uses}"
        if self._n_uses == 1:
            return f"1 remaining {self._use_term}."
        return f"Remaining {self.uses_str}: {self._n_uses}"

    @property
    def depleted_msg(self) -> str | None:
        """String describing the item's loss of its last use.

        None value hides the message from the player.
        Default message overridden by the Weapon and Armour subclasses.
        """
        if self._use_term == "":
            DEFAULT_DEPLETED_MSG = f"You lost the {self._name}."
        else:
            DEFAULT_DEPLETED_MSG = f"No more {self.uses_str} left."
        if self._depleted_msg == "":
            if self._use_term is None:
                return None
            return DEFAULT_DEPLETED_MSG
        return self._depleted_msg

    @property
    def item_desc(self) -> str | None:
        """Item description, providing non-mechanical information.

        Displayed on pick up and after inspection, if it exists.
        """
        return self._item_desc

    @property
    def placement_desc(self) -> str | None:
        """Description of the item's placement in a room.

        Only used if the item is placed loosely in a room.
        """
        return self._placement_desc

    def __str__(self) -> str:
        str_list = [f"{self._name}"]
        if self.has_limited_uses and self.n_uses_str is not None:
            str_list.append(f"({self.n_uses_str})")
        return " ".join(str_list)


class Weapon(Item):
    """Item that can be equipped to increase attack power.

    Args:
        name: Name of the weapon.
        atk: ATK of the weapon.
            None value causes the weapon to insta-kill enemies.
        item_desc: Description of the weapon. Defaults to None, which means
            the weapon has no description and inspecting it will
            show the NoItemDescriptionError's error message
        placement_desc: Description of the weapon's loose placement in a room.
            Defaults to None, which means the weapon isn't placed in a room.
        n_uses: Amount of remaining uses of the weapon. Reduced by interacting
            with a MayRequireItems object that requires this weapon
            or attacking an enemy with this weapon.
            None value means the weapon doesn't have limited uses.
        use_term: Term used to describe the weapon's remaining uses.
            None value causes this information to be hidden from the player.
        use_term_is_countable: Boolean indicating if the weapon's
            use term is countable. If true, causes the uses_str property
            to add an 's' to the use term if the weapon
            currently doesn't have a singular use.
        use_msg: Message describing the weapon's usage.
            Defaults to an empty string, which means the default
            use message will be used instead
            (f"Your {self._name} lost 1 {self._use_term}."),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
        depleted_msg: Message describing the weapon's loss
            of all remaining uses. Defaults to an empty string,
            which means the default message will be used instead
            (f"Your {self._name}'s broken." if the use term is "durability",
            f"You lost the {self._name}." if the use term is an empty string,
            f"No more {self.uses_str} left." for other use terms),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
    """

    def __init__(
        self,
        name: str,
        atk: int | None,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_term: str | None = "durability",
        use_term_is_countable: bool = False,
        use_msg: str | None = "",
        depleted_msg: str | None = "",
    ) -> None:
        self._type = "Weapon"
        self._atk = atk
        super().__init__(
            name,
            item_desc,
            placement_desc,
            n_uses,
            use_term,
            use_term_is_countable,
            use_msg,
            depleted_msg,
        )
        self._type = "Weapon"
        #  written twice so that the type is at the top
        #  and doesn't get overwritten by the Item type
        return

    @property
    def atk(self) -> int | None:
        """Amount of damage dealt to enemy upon attack.

        The weapon instakills if the value is None.
        """
        return self._atk

    def use(self) -> str | None:
        """Reduce remaining uses by 1 and return a use message.

        None value hides the message from the player.
        """
        if not self.has_limited_uses:
            return None
        DEFAULT_USE_MSG = f"Your {self._name} lost 1 {self._use_term}."
        self._n_uses -= 1
        if self._use_msg == "":
            if self._use_term is None:
                return None
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def depleted_msg(self) -> str | None:
        """String printed when the item loses its last use.

        None value hides the message from the player.
        """
        DEFAULT_DEPLETED_DURABILITY_MSG = f"Your {self._name}'s broken."
        if self._use_term == "":
            DEFAULT_DEPLETED_MSG = f"You lost the {self._name}."
        else:
            DEFAULT_DEPLETED_MSG = f"No more {self.uses_str} left."
        if self._depleted_msg == "":
            if self._use_term is None:
                return None
            if self._use_term == "durability":
                return DEFAULT_DEPLETED_DURABILITY_MSG
            return DEFAULT_DEPLETED_MSG
        return self._depleted_msg

    def __str__(self) -> str:
        if self._atk is None:
            str_list = [f"{self._name} (Weapon: Instakill"]
        else:
            str_list = [f"{self._name} (Weapon: {self._atk} ATK"]
        if self.has_limited_uses and self.n_uses_str is not None:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)


class Armour(Item):
    """Item that can be equipped to increase defence.

    Args:
        name: Name of the armour.
        defence: DEF of the armour.
            None value causes the player to become invincible.
        item_desc: Description of the armour. Defaults to None, which means
            the armour has no description and inspecting it will
            show the NoItemDescriptionError's error message
        placement_desc: Description of the armour's loose placement in a room.
            Defaults to None, which means the armour isn't placed in a room.
        n_uses: Amount of remaining uses of the armour. Reduced by interacting
            with a MayRequireItems object that requires this armour
            or getting attacked by an enemy.
            None value means the armour doesn't have limited uses.
        use_term: Term used to describe the armour's remaining uses.
            None value causes this information to be hidden from the player.
        use_term_is_countable: Boolean indicating if the armour's
            use term is countable. If true, causes the uses_str property
            to add an 's' to the use term if the armour
            currently doesn't have a singular use.
        use_msg: Message describing the armour's usage.
            Defaults to an empty string, which means the default
            use message will be used instead
            (f"Your {self._name} lost 1 {self._use_term}."),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
        depleted_msg: Message describing the armour's loss
            of all remaining uses. Defaults to an empty string,
            which means the default message will be used instead
            (f"Your {self._name}'s broken." if the use term is "durability",
            f"You lost the {self._name}." if the use term is an empty string,
            f"No more {self.uses_str} left." for other use terms),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player."""

    def __init__(
        self,
        name: str,
        defence: int | None,
        item_desc: str | None = None,
        placement_desc: str | None = None,
        n_uses: int | None = None,
        use_term: str | None = "durability",
        use_term_is_countable: bool = False,
        use_msg: str | None = "",
        depleted_msg: str | None = "",
    ) -> None:
        self._type = "Armour"
        self._defence = defence
        super().__init__(
            name,
            item_desc,
            placement_desc,
            n_uses,
            use_term,
            use_term_is_countable,
            use_msg,
            depleted_msg,
        )
        self._type = "Armour"
        #  written twice so that the type is at the top
        #  and doesn't get overwritten by the Item type
        return

    @property
    def defence(self) -> int | None:
        """Reduces damage taken by a flat value.

        The armour provides invulnerability if the value is None.
        """
        return self._defence

    def use(self) -> str | None:
        """Reduce remaining uses by 1 and return a use message.

        None value hides the message from the player.
        """
        if not self.has_limited_uses:
            return None
        self._n_uses -= 1
        DEFAULT_USE_MSG = f"Your {self._name} lost 1 {self._use_term}."
        if self._use_msg == "":
            if self._use_term is None:
                return None
            return DEFAULT_USE_MSG
        return self._use_msg

    @property
    def depleted_msg(self) -> str | None:
        """String printed when the item loses its last use.

        None value hides the message from the player.
        """
        DEFAULT_DEPLETED_DURABILITY_MSG = f"Your {self._name}'s broken."
        if self._use_term == "":
            DEFAULT_DEPLETED_MSG = f"You lost the {self._name}."
        else:
            DEFAULT_DEPLETED_MSG = f"No more {self.uses_str} left."
        if self._depleted_msg == "":
            if self._use_term is None:
                return None
            if self._use_term == "durability":
                return DEFAULT_DEPLETED_DURABILITY_MSG
            return DEFAULT_DEPLETED_MSG
        return self._depleted_msg

    def __str__(self) -> str:
        if self._defence is None:
            str_list = [f"{self._name} (Armour: Invulnerability"]
        else:
            str_list = [f"{self._name} (Armour: {self._defence} DEF"]
        if self.has_limited_uses and self.n_uses_str is not None:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)


class HealingItem(Item):
    """Item that can be used to restore HP.

    Args:
        name: Name of the item.
        heal_val: Healing value of the item.
            None value heals the player to full HP.
        n_uses: Amount of remaining uses of the item. Reduced by interacting
            with a MayRequireItems object that requires this item.
            None value means the item doesn't have limited uses.
        use_term: Term used to describe the item's remaining uses.
            Empty string causes the game to describe this information
            with only the number of remaining uses.
            None value causes this information to be hidden from the player.
        use_term_is_countable: Boolean indicating if the item's
            use term is countable. If true, causes the uses_str property
            to add an 's' to the use term if the item
            currently doesn't have a singular use.
        use_msg: Message describing the item's usage.
            Defaults to an empty string, which means the default use message
            will be used instead (f"Used the {self._name}"),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
        depleted_msg: Message describing the item's loss of all remaining uses.
            Defaults to an empty string, which means the default message
            will be used instead (f"No more {self.uses_str} left." or
            f"You lost the {self._name}." if the use term is an empty string),
            unless the use term is None (which hides the default message).
            None value causes the message to be hidden from the player.
        item_desc: Description of the item. Defaults to None, which means
            the item has no description and inspecting it will
            show the NoItemDescriptionError's error message
            ("\\nNo description.").
        placement_desc: Description of the item's loose placement in a room.
            Defaults to None, which means the item isn't placed in a room.
    """

    def __init__(
        self,
        name: str,
        heal_val: int | None,
        n_uses: int | None = 1,
        use_term: str | None = "use",
        use_term_is_countable: bool = True,
        use_msg: str | None = "",
        depleted_msg: str | None = "",
        item_desc: str | None = None,
        placement_desc: str | None = None,
    ) -> None:
        self._type = "HealingItem"
        self._heal_val = heal_val
        super().__init__(
            name,
            item_desc,
            placement_desc,
            n_uses,
            use_term,
            use_term_is_countable,
            use_msg,
            depleted_msg,
        )
        self._type = "HealingItem"
        #  written twice so that the type is at the top
        #  and doesn't get overwritten by the Item type
        return

    @property
    def heal_val(self) -> int | None:
        """Heal value. Item heals to full HP if the value is None."""
        return self._heal_val

    def __str__(self) -> str:
        if self._heal_val is None:
            str_list = [f"{self._name} (Healing Item: Full Heal"]
        else:
            str_list = [f"{self._name} (Healing Item: +{self._heal_val} HP"]
        if self.has_limited_uses and self.n_uses_str is not None:
            str_list.append(f", {self.n_uses_str}")
        str_list.append(")")
        return "".join(str_list)
