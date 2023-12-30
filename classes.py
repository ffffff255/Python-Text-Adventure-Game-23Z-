"""The game's object classes."""

import json


PLAYER_MAX_HP = 100
DEFAULT_PLAYER_ATK = 5
DEFAULT_PLAYER_DEF = 0

DEFAULT_ENEMY_HP = 10
DEFAULT_ENEMY_ATK = 10
DEFAULT_ENEMY_DEF = 0


class NamedObject:
    """Object that has a name."""

    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name


class LimitedUses:
    """Object that can be used/interacted with n times."""

    def __init__(self, n_uses: int = 1) -> None:
        self._n_uses = n_uses

    @property
    def n_uses(self) -> int:
        return self._n_uses

    def use(self) -> None:
        """Reduce remaining uses by 1."""
        self._n_uses -= 1

    @property
    def is_depleted(self) -> bool:
        return self._n_uses < 1


class Item(NamedObject):
    """Object that can be added to the player's inventory."""

    def __init__(self, name: str, room_desc: str = None) -> None:
        super().__init__(name)
        self._room_desc = room_desc

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory."""
        return f"- {self._name}"

    @property
    def room_desc(self) -> str:
        """Description of the item's placement in a room.

        Only used if the item is placed loosely in a room.
        """
        return self._room_desc


class KeyItem(Item, LimitedUses):
    """Item that may be required by interactions/connections/containers."""

    def __init__(
        self, name: str, n_uses: int = 1, room_desc: str = None
    ) -> None:
        self._type = "KeyItem"
        Item.__init__(self, name, room_desc)
        LimitedUses.__init__(self, n_uses)

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type and amount of uses.
        """
        str1 = f"- {self._name} (Key Item,"
        str2 = f" {self._n_uses} use{'' if self._n_uses == 1 else 's'})"
        return str1 + str2


class Weapon(Item):
    """Item that can be equipped to increase attack power."""

    def __init__(self, name: str, atk: int, room_desc: str = None) -> None:
        self._type = "Weapon"
        super().__init__(name, room_desc)
        self._atk = atk

    @property
    def atk(self) -> int:
        """Amount of damage dealt to enemy upon attack."""
        return self._atk

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type and ATK modifier.
        """
        return f"- {self._name} (Weapon: {self._atk} ATK)"


class Armour(Item):
    """Item that can be equipped to increase defence."""

    def __init__(self, name: str, defence: int, room_desc: str = None) -> None:
        self._type = "Armour"
        super().__init__(name, room_desc)
        self._defence = defence

    @property
    def defence(self) -> int:
        """Reduces damage taken by a flat value."""
        return self._defence

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type and DEF bonus.
        """
        return f"- {self._name} (Armour: {self._defence} DEF)"


class HealingItem(Item, LimitedUses):
    """Item that can be used to restore HP."""

    def __init__(
        self,
        name: str,
        heal_val: int = None,
        n_uses: int = 1,
        room_desc: str = None,
    ) -> None:
        self._type = "HealingItem"
        Item.__init__(self, name, room_desc)
        LimitedUses.__init__(self, n_uses)
        self._heal_val = heal_val

    @property
    def heal_val(self) -> int:
        """Heal value. Item heals to full HP if the value is None."""
        return self._heal_val

    @property
    def inv_name(self) -> str:
        """String printed to represent the item in the player's inventory.

        Displays item name, type and amount of uses.
        """
        if self._heal_val:
            str1 = f"- {self._name} (Consumable: +{self._heal_val} HP,"
        else:
            str1 = f"- {self._name} (Consumable: full heal,"
        str2 = f" {self._n_uses} use{'' if self._n_uses == 1 else 's'})"
        return str1 + str2


class MayRequireItem:
    """Object that may require a key item to open/interact with it."""

    def __init__(
        self,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ) -> None:
        self._req_item_name = req_item_name
        self._no_req_item_msg = no_req_item_msg

    @property
    def req_item_name(self) -> str:
        return self._req_item_name

    @property
    def no_req_item_msg(self) -> str:
        """String printed when the player doesn't have the req item."""
        return self._no_req_item_msg


class Container(NamedObject, MayRequireItem):
    """Object that contains items and can be searched by the player.

    Searching it moves its contents to the player's inventory.
    """

    def __init__(
        self,
        name: str,
        contents: list[Item] = None,
        search_msg: str = None,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ) -> None:
        self._type = "Container"
        NamedObject.__init__(self, name)
        MayRequireItem.__init__(self, req_item_name, no_req_item_msg)
        self._contents = contents if contents else []
        self._search_msg = search_msg

    @property
    def contents(self) -> list[Item]:
        """Items contained by the container."""
        return self._contents

    @property
    def search_msg(self) -> str:
        """String printed when the player searches the object."""
        if self._search_msg:
            return self._search_msg
        else:
            output_list = [
                f"\nIn the {self._name} you find:",
            ]
            for item in self._contents:
                if item.name[0] != "_":
                    output_list.append(item.inv_name)
            return "\n".join(output_list)

    def empty(self) -> None:
        """Empty the container."""
        self._contents = []

    @property
    def is_empty(self) -> bool:
        return len(self._contents) == 0


class Interaction(MayRequireItem, LimitedUses):
    """Object that can be interacted with a limited amount of times.

    Interacting with it grants the player a reward.
    """

    def __init__(
        self,
        reward: list[Item],
        interact_msg: str,
        depleted_msg: str,
        n_uses: int = 1,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ):
        self._type = "Interaction"
        MayRequireItem.__init__(self, req_item_name, no_req_item_msg)
        LimitedUses.__init__(self, n_uses)
        self._reward = reward
        self._interact_msg = interact_msg
        self._depleted_msg = depleted_msg

    @property
    def reward(self) -> list[Item]:
        """Items given to the player upon interaction."""
        return self._reward

    @property
    def interact_msg(self) -> str:
        """String printed when the player interacts with the object."""
        return self._interact_msg

    @property
    def depleted_msg(self) -> str:
        """String printed when the object no longer has any uses left."""
        return self._depleted_msg


class Connection(MayRequireItem):
    """Object that serves as a link between two rooms.

    Targeting it with the "move" command sets the current room
    to the connection's next room.
    """

    def __init__(
        self,
        next_room_name: str,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ) -> None:
        self._type = "Connection"
        super().__init__(req_item_name, no_req_item_msg)
        self._next_room_name = next_room_name

    @property
    def next_room_name(self) -> str:
        """Name of the room the connection leads to."""
        return self._next_room_name

    def open(self) -> None:
        """Remove KeyItem requirement.

        Used when the player first passes through the connection
        with the required item.
        """
        self._req_item_name = None


class Enemy(NamedObject):
    """Class for hostile NPCs."""

    def __init__(
        self,
        name: str,
        hp: int = DEFAULT_ENEMY_HP,
        max_hp: int = DEFAULT_ENEMY_HP,
        atk: int = DEFAULT_ENEMY_ATK,
        defence: int = DEFAULT_ENEMY_DEF,
    ) -> None:
        self._type = "Enemy"
        super().__init__(name)
        self._hp = hp
        self._max_hp = max_hp
        self._atk = atk
        self._defence = defence

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @property
    def atk(self) -> int:
        return self._atk

    def take_dmg(self, dmg: int) -> str:
        """Reduce hp by damage (reduced by DEF).

        Print and return messages signaling the damage
        and potentially the enemy's death.
        """
        dmg_taken = dmg - self._defence
        str_list = [
            f"\nThe {self._name} took {dmg_taken} damage!",
        ]
        self._hp -= dmg_taken
        if self._hp < 0:
            str_list.append(f"The {self._name} died!")
        message = "\n".join(str_list)
        print(message)
        return message

    @property
    def is_dead(self) -> bool:
        return self._hp < 1


class Room(NamedObject):
    """Class for dungeon rooms."""

    def __init__(
        self,
        name: str,
        introduction: str,
        description: str,
        returnal: str,
        connections: dict[str, Connection],
        containers: dict[str, Container] = None,
        interactions: dict[str, Interaction] = None,
        items: dict[str, Item] = None,
        enemies: dict[str, Enemy] = None,
        explored: bool = False,
    ) -> None:
        self._type = "Room"
        super().__init__(name)
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._connections = connections
        self._containers = containers if containers else {}
        self._interactions = interactions if interactions else {}
        self._items = items if items else {}
        self._enemies = enemies if enemies else {}
        self._explored = explored

    @property
    def entry_msg(self) -> str:
        """String printed when the player enters the room.

        Returns different values depending on whether the
        player has already been in the room and left it.
        """
        if self._explored:
            return self._returnal
        else:
            return self._introduction

    @property
    def items(self) -> dict[str, Item]:
        """Loose items inside the room."""
        return self._items

    @property
    def item_names(self) -> list[str]:
        return list(self._items.keys())

    @property
    def item_list(self) -> list[Item]:
        return list(self._items.values())

    def remove_item(self, item_name: str) -> None:
        self._items.pop(item_name)

    @property
    def item_descriptions(self) -> str:
        """Description of loose items and their placement in the room."""
        if self._items:
            desc_intro = "There are some items in the room:\n"
            item_descs = [item.room_desc for item in self.item_list]
            item_descs[0] = item_descs[0].capitalize()
            return desc_intro + ",\n".join(item_descs) + "."
        else:
            return "There are no items in the room."

    @property
    def total_decription(self) -> str:
        """Description of both the room and the loose items within it."""
        return "\n".join((self._description, self.item_descriptions))

    def mark_as_explored(self) -> None:
        self._explored = True

    @property
    def enemies(self) -> dict[str, Enemy]:
        """Enemies inside the room. If they exist, the player enters combat."""
        return self._enemies

    @property
    def enemy_names(self) -> list[str]:
        return list(self._enemies.keys())

    def remove_enemy(self, enemy_name: str) -> None:
        self._enemies.pop(enemy_name)

    @property
    def connections(self) -> dict[str, Connection]:
        """Connections to other rooms from this room."""
        return self._connections

    @property
    def connection_names(self) -> list[str]:
        return list(self._connections.keys())

    @property
    def containers(self) -> dict[str, Container]:
        """Item containers located in this room."""
        return self._containers

    @property
    def container_names(self) -> list[str]:
        return list(self._containers.keys())

    @property
    def interactions(self) -> dict[str, Interaction]:
        """interaction objects in this room."""
        return self._interactions

    @property
    def interaction_names(self) -> list[str]:
        return list(self._interactions.keys())


class Player:
    """Class used for the player character."""

    def __init__(
        self,
        hp: int = PLAYER_MAX_HP,
        max_hp: int = PLAYER_MAX_HP,
        unarmed_atk: int = DEFAULT_PLAYER_ATK,
        unarmoured_def: int = DEFAULT_PLAYER_DEF,
        inv: list[Item] = None,
        weapon_index: int = None,
        armour_index: int = None,
    ) -> None:
        self._type = "Player"
        self._hp = hp
        self._max_hp = max_hp
        self._unarmed_atk = unarmed_atk
        self._unarmoured_def = unarmoured_def
        self._inv = inv if inv else []
        self._weapon_index = weapon_index
        self._armour_index = armour_index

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

    def add_to_inv(self, item: Item) -> None:
        self._inv.append(item)

    @property
    def weapon_index(self) -> int:
        """Points to the item which is equipped as the player's weapon."""
        return self._weapon_index

    @weapon_index.setter
    def weapon_index(self, new_index: int) -> None:
        self._weapon_index = new_index

    @property
    def has_weapon(self) -> bool:
        return self._weapon_index is not None

    @property
    def weapon(self) -> Weapon:
        return self._inv[self._weapon_index]

    @property
    def atk(self) -> int:
        """Player attack power, possibly overridden by their weapon.

        Determines damage dealt to enemy upon attack.
        """
        if self.has_weapon:
            return self.weapon.atk
        else:
            return self._unarmed_atk

    @property
    def armour_index(self) -> int:
        """Points to the item which is equipped as the player's armour."""
        return self._armour_index

    @armour_index.setter
    def armour_index(self, new_index: int) -> int:
        self._armour_index = new_index

    @property
    def has_armour(self) -> bool:
        return self._armour_index is not None

    @property
    def armour(self) -> Armour:
        return self._inv[self._armour_index]

    @property
    def defence(self) -> int:
        """Player defence stat, lowers incoming damage by its flat value."""
        if self.has_armour:
            return self.armour.defence
        else:
            return self._unarmoured_def

    def remove_from_inv(self, item: Item) -> None:
        """Remove an item from the player's inventory.

        Requires updating the equipped item indexes
        to avoid having them point to wrong items.
        """
        match (self.has_weapon, self.has_armour):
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

    def heal(self, heal_val: int = None) -> None:
        """Heal the player by a given value (or to full, by default).

        If the heal causes the player's health to exceed max HP,
        set to max HP instead.
        """
        if heal_val:
            self._hp = min(self._hp + heal_val, self._max_hp)
        else:
            self._hp = self._max_hp

    def take_dmg(self, dmg: int) -> str:
        """Lower player HP depending on the damage and the player's defence.

        Print and return messages signaling the damage
        and potentially the player's death.
        """
        dmg_taken = dmg - self.defence
        if dmg_taken < 0:
            dmg_taken = 0
        str_list = [
            f"You took {dmg_taken} damage!",
        ]
        self._hp -= dmg_taken
        if self._hp < 0:
            str_list.append("You died!")
        message = "\n".join(str_list)
        print(message)
        return message


class CustomDecoder(json.JSONDecoder):
    """Decoder used to load game config/save JSON files."""

    def __init__(self, *args, **kwargs):
        json.JSONDecoder.__init__(
            self, object_hook=self.object_hook, *args, **kwargs
        )

    def object_hook(self, obj):
        if "_type" not in obj:
            return obj
        type = obj["_type"]
        match type:
            case "KeyItem":
                return KeyItem(obj["_name"], obj["_n_uses"], obj["_room_desc"])
            case "Weapon":
                return Weapon(obj["_name"], obj["_atk"], obj["_room_desc"])
            case "Armour":
                return Armour(obj["_name"], obj["_defence"], obj["_room_desc"])
            case "HealingItem":
                return HealingItem(
                    obj["_name"],
                    obj["_heal_val"],
                    obj["_n_uses"],
                    obj["_room_desc"],
                )
            case "Container":
                return Container(
                    obj["_name"],
                    obj["_contents"],
                    obj["_search_msg"],
                    obj["_req_item_name"],
                    obj["_no_req_item_msg"],
                )
            case "Interaction":
                return Interaction(
                    obj["_reward"],
                    obj["_interact_msg"],
                    obj["_depleted_msg"],
                    obj["_n_uses"],
                    obj["_req_item_name"],
                    obj["_no_req_item_msg"],
                )
            case "Connection":
                return Connection(
                    obj["_next_room_name"],
                    obj["_req_item_name"],
                    obj["_no_req_item_msg"],
                )
            case "Enemy":
                return Enemy(
                    obj["_name"],
                    obj["_hp"],
                    obj["_max_hp"],
                    obj["_atk"],
                    obj["_defence"],
                )
            case "Room":
                return Room(
                    obj["_name"],
                    obj["_introduction"],
                    obj["_description"],
                    obj["_returnal"],
                    obj["_connections"],
                    obj["_containers"],
                    obj["_interactions"],
                    obj["_items"],
                    obj["_enemies"],
                    obj["_explored"],
                )
            case "Player":
                return Player(
                    obj["_hp"],
                    obj["_max_hp"],
                    obj["_unarmed_atk"],
                    obj["_unarmoured_def"],
                    obj["_inv"],
                    obj["_weapon_index"],
                    obj["_armour_index"],
                )
        return obj
