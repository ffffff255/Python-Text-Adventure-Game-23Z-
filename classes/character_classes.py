"""Classes for the player and enemy characters."""

from .fundamental_classes import NamedObject
from .item_classes import Item, Weapon, Armour

DEFAULT_PLAYER_HP = 100
DEFAULT_PLAYER_ATK = 5
DEFAULT_PLAYER_DEF = 0

DEFAULT_ENEMY_HP = 10
DEFAULT_ENEMY_ATK = 10
DEFAULT_ENEMY_DEF = 0


class Enemy(NamedObject):
    """Class for hostile NPCs.

    Args:
        name: Name of the enemy.
        hp: Current HP of the enemy.
        max_hp: Maximum HP of the enemy.
        atk: ATK of the enemy. None value insta-kills the player,
            unless their DEF is also None.
        defence: DEF of the enemy. None value makes the enemy invulnerable,
            unless the player's ATK is also None.
        attack_msg: Message describing the enemy's attack.
            Defaults to an empty string, which means the default message
            will be used instead (f"The {self._name} attacks!")
        death_msg: Message describing the enemy's death.
            Defaults to an empty string, which means the default message
            will be used instead (f"The {self._name} died!")
    """

    def __init__(
        self,
        name: str,
        hp: int = DEFAULT_ENEMY_HP,
        max_hp: int = DEFAULT_ENEMY_HP,
        atk: int | None = DEFAULT_ENEMY_ATK,
        defence: int | None = DEFAULT_ENEMY_DEF,
        attack_msg: str = "",
        death_msg: str = "",
    ) -> None:
        self._type = "Enemy"
        super().__init__(name)
        self._hp = hp
        self._max_hp = max_hp
        self._atk = atk
        self._defence = defence
        self._attack_msg = attack_msg
        self._death_msg = death_msg
        return

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def atk(self) -> int | None:
        """Enemy attack power.

        None value causes instakill unless the player
        is invulnerable (if the player's DEF is also None)
        """
        return self._atk

    @property
    def attack_msg(self) -> str:
        """Message indicating the enemy's attack."""
        DEFAULT_ATTACK_MSG = f"The {self._name} attacks!"
        if self._attack_msg == "":
            return DEFAULT_ATTACK_MSG
        return self._attack_msg

    def take_dmg(self, dmg: int | None) -> str:
        """Reduce hp by damage (reduced by DEF).

        Insta-kill if the damage is None.
        Enemy is invulnerable to normal damage
        if their DEF is None.
        Return message signaling the damage
        and potentially the enemy's death.
        """
        if dmg is None:
            self._hp = 0
            return f"\n{self.death_msg}"
        if self._defence is None:
            return f"\nThe {self._name} is invulnerable!"
        dmg_taken = max(0, dmg - self._defence)
        str_list = [f"\nThe {self._name} took {dmg_taken} damage!"]
        self._hp -= dmg_taken
        if self.is_dead:
            str_list.append(self.death_msg)
        message = "\n".join(str_list)
        return message

    @property
    def is_dead(self) -> bool:
        return self._hp <= 0

    @property
    def death_msg(self) -> str:
        """Message indicating the enemy's death."""
        DEFAULT_DEATH_MSG = f"The {self._name} died!"
        if self._death_msg == "":
            return DEFAULT_DEATH_MSG
        return self._death_msg


class Player:
    """Class used for the player character.

    Args:
        hp: The player's current HP.
        max_hp: The player's max HP.
        unarmed_atk: The player's ATK when they're unarmed.
            None value insta-kills the enemy.
        unarmoured_def: The player's DEF when they're unarmoured.
            None value makes the player invulnerable.
        inv: The player's inventory.
        weapon_index: Index of the player's weapon in the inventory.
            None if the player is unarmed.
        armour_index: Index of the player's armour in the inventory.
            None if the player is unarmoured.
    """

    def __init__(
        self,
        hp: int = DEFAULT_PLAYER_HP,
        max_hp: int = DEFAULT_PLAYER_HP,
        unarmed_atk: int | None = DEFAULT_PLAYER_ATK,
        unarmoured_def: int | None = DEFAULT_PLAYER_DEF,
        inv: list[Item] = None,
        weapon_index: int | None = None,
        armour_index: int | None = None,
    ) -> None:
        self._type = "Player"
        self._hp = hp
        self._max_hp = max_hp
        self._unarmed_atk = unarmed_atk
        self._unarmoured_def = unarmoured_def
        self._inv = inv if inv else []
        self._weapon_index = weapon_index
        self._armour_index = armour_index
        return

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def is_alive(self) -> bool:
        return self._hp > 0

    @property
    def inv(self) -> list[Item]:
        """Player inventory."""
        return self._inv

    @property
    def inv_item_names(self) -> list[str]:
        return [item.name for item in self._inv]

    def get_inv_item(
        self, item_name: str, return_index: bool = False
    ) -> Item | tuple[Item, int]:
        """Return item object from inventory with the given name.

        Optionally may also return the item's index.
        """
        item_index = self.inv_item_names.index(item_name)
        if return_index:
            return self._inv[item_index], item_index
        return self._inv[item_index]

    def add_to_inv(self, item: Item) -> None:
        self._inv.append(item)
        return

    @property
    def weapon_index(self) -> int:
        """Index of the item which is equipped as the player's weapon."""
        return self._weapon_index

    @weapon_index.setter
    def weapon_index(self, new_index: int) -> None:
        self._weapon_index = new_index
        return

    @property
    def has_weapon(self) -> bool:
        return self._weapon_index is not None

    @property
    def weapon(self) -> Weapon:
        """Equipped weapon object."""
        return self._inv[self._weapon_index]

    @property
    def atk(self) -> int | None:
        """Player attack power, possibly overridden by their weapon.

        Determines damage dealt to enemy upon attack.
        None value instakills enemies even if they're invulnerable
        (if their DEF is None).
        """
        if self.has_weapon:
            return self.weapon.atk
        else:
            return self._unarmed_atk

    @property
    def armour_index(self) -> int:
        """Index of the item which is equipped as the player's armour."""
        return self._armour_index

    @armour_index.setter
    def armour_index(self, new_index: int) -> None:
        self._armour_index = new_index
        return

    @property
    def has_armour(self) -> bool:
        return self._armour_index is not None

    @property
    def armour(self) -> Armour:
        """Equipped armour object."""
        return self._inv[self._armour_index]

    @property
    def defence(self) -> int | None:
        """Player defence stat, lowers incoming damage by its flat value.

        None value makes the player invulnerable even if the enemy instakills
        (if their DMG is None)."""
        if self.has_armour:
            return self.armour.defence
        else:
            return self._unarmoured_def

    @property
    def equipment_status(self) -> tuple[bool, bool]:
        """Tuple indicating equipped item types."""
        return self.has_weapon, self.has_armour

    def remove_from_inv(self, item: Item) -> None:
        """Remove an item from the player's inventory.

        Update the equipped item indexes
        to avoid having them point to wrong items.
        """
        match self.equipment_status:
            case (False, False):
                self._inv.remove(item)
            case (True, False):
                weapon_name = self.weapon.name
                self._inv.remove(item)
                self._weapon_index = self.inv_item_names.index(weapon_name)
            case (False, True):
                armour_name = self.armour.name
                self._inv.remove(item)
                self._armour_index = self.inv_item_names.index(armour_name)
            case (True, True):
                weapon_name = self.weapon.name
                armour_name = self.armour.name
                self._inv.remove(item)
                self._weapon_index = self.inv_item_names.index(weapon_name)
                self._armour_index = self.inv_item_names.index(armour_name)
        return

    def heal(self, heal_val: int | None) -> str:
        """Heal the player by a given value.

        None value fully heals the player.
        If the heal causes the player's health to exceed max HP,
        set to max HP instead.
        Return message signaling the regained health.
        """
        prev_hp = self._hp
        if heal_val is None:
            self._hp = self._max_hp
        else:
            self._hp = min(self._hp + heal_val, self._max_hp)
        hp_diff = self._hp - prev_hp
        if hp_diff < 0:
            return f"You lost {abs(hp_diff)} HP!"
        return f"You regained {hp_diff} HP!"

    def use_weapon(self) -> str | None:
        """Reduce equipped weapon uses.

        Return messages indicating the lost use
        and potentially weapon depletion.
        Return None if the player doesn't have
        a limited use weapon equipped,
        or if the usage messages are hidden.
        """
        if self.has_weapon and self.weapon.has_limited_uses:
            str_list = []
            use_msg = self.weapon.use()
            if use_msg is not None:
                str_list.append(use_msg)
            if self.weapon.is_depleted:
                if self.weapon.depleted_msg is not None:
                    str_list.append(self.weapon.depleted_msg)
                weapon = self.weapon
                self._weapon_index = None
                self.remove_from_inv(weapon)
            if str_list:
                return "\n".join(str_list)
        return None

    def use_armour(self) -> str | None:
        """Reduce equipped armour uses.

        Return messages indicating the lost use
        and potentially armour depletion.
        Return None if the player doesn't have
        a limited use armour equipped,
        or if the usage messages are hidden.
        """
        if self.has_armour and self.armour.has_limited_uses:
            str_list = []
            use_msg = self.armour.use()
            if use_msg is not None:
                str_list.append(use_msg)
            if self.armour.is_depleted:
                if self.armour.depleted_msg is not None:
                    str_list.append(self.armour.depleted_msg)
                armour = self.armour
                self._armour_index = None
                self.remove_from_inv(armour)
            if str_list:
                return "\n".join(str_list)
        return None

    def take_dmg(self, dmg: int | None) -> str:
        """Lower player HP depending on the damage and the player's defence.

        Player is invulnerable (takes no damage) if their DEF is None.
        Instakill if the DMG is None and the player isn't invulnerable.
        May break armour (remove it from inv) if the armour
        has limited uses and becomes depleted after taking damage.
        Return message signaling the damage
        and potentially the player's death.
        """

        if dmg is None and self.defence is not None:
            self._hp = 0
            return "You died!"
        if self.defence is None:
            str_list = ["You are invulnerable!"]
        else:
            dmg_taken = max(0, dmg - self.defence)
            str_list = [f"You took {dmg_taken} damage!"]
            self._hp -= dmg_taken
        use_msg = self.use_armour()
        if use_msg is not None:
            str_list.append(use_msg)
        if not self.is_alive:
            str_list.append("You died!")
        message = "\n".join(str_list)
        return message
