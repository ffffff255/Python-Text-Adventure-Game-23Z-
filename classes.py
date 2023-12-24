DEFAULT_PLAYER_HP = 20
DEFAULT_PLAYER_ATK = 5
DEFAULT_PLAYER_DEF = 0

DEFAULT_ENEMY_HP = 20
DEFAULT_ENEMY_ATK = 5
DEFAULT_ENEMY_DEF = 0


class NamedObject:
    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name


class LimitedUses:
    def __init__(self, n_uses: int = 1) -> None:
        self._n_uses = n_uses

    def use(self) -> None:
        self._n_uses -= 1

    @property
    def is_depleted(self) -> bool:
        return self._n_uses < 1


class Item(NamedObject):
    def __init__(self, name: str, room_desc: str = None) -> None:
        super().__init__(name)
        self._room_desc = room_desc

    @property
    def room_desc(self) -> str:
        return self._room_desc

    @property
    def inv_name(self) -> str:
        return f"- {self._name}"


class KeyItem(Item, LimitedUses):
    def __init__(
        self, name: str, n_uses: int = 1, room_desc: str = None
    ) -> None:
        Item.__init__(self, name, room_desc)
        LimitedUses.__init__(self, n_uses)

    @property
    def inv_name(self) -> str:
        str1 = f"- {self._name} (Key Item,"
        str2 = f" {self._n_uses} use{'s' if self._n_uses > 1 else ''})"
        return str1 + str2


class Weapon(Item):
    def __init__(
        self, name: str, attack_power: int, room_desc: str = None
    ) -> None:
        super().__init__(name, room_desc)
        self._atk = attack_power

    @property
    def atk(self) -> int:
        return self._atk

    @property
    def inv_name(self) -> str:
        return f"- {self._name} (Weapon: {self._atk} ATK)"

    def __str__(self) -> str:
        return f"{self._name} ({self._atk} ATK)"


class Armour(Item):
    def __init__(self, name: str, defence: int, room_desc: str = None) -> None:
        super().__init__(name, room_desc)
        self._defence = defence

    @property
    def defence(self) -> int:
        return self._defence

    @property
    def inv_name(self) -> str:
        return f"- {self._name} (Armour: {self._defence} DEF)"

    def __str__(self) -> str:
        return f"{self._name} ({self._defence} DEF)"


class HealingItem(Item, LimitedUses):
    def __init__(
        self,
        name: str,
        heal_val: int,
        n_uses: int = 1,
        room_desc: str = None,
    ) -> None:
        Item.__init__(self, name, room_desc)
        LimitedUses.__init__(self, n_uses)
        self._heal_val = heal_val

    @property
    def heal_val(self) -> int:
        return self._heal_val

    @property
    def inv_name(self) -> str:
        str1 = f"- {self._name} (Consumable: +{self._heal_val} HP,"
        str2 = f" {self._n_uses} use{'s' if self._n_uses > 1 else ''})"
        return str1 + str2


class MayRequireItem:
    DEFAULT_NO_REQ_ITEM_MSG = "\nYou don't have the required item!\n"

    def __init__(
        self,
        req_item_name: str = None,
        no_req_item_msg: str = DEFAULT_NO_REQ_ITEM_MSG,
    ) -> None:
        self._req_item_name = req_item_name
        self._no_req_item_msg = no_req_item_msg

    @property
    def req_item_name(self) -> str:
        return self._req_item_name

    @property
    def no_req_item_msg(self) -> str:
        return self._no_req_item_msg


class Container(NamedObject, MayRequireItem):
    def __init__(
        self,
        name: str,
        contents: list = None,
        search_msg: str = None,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ) -> None:
        NamedObject.__init__(self, name)
        MayRequireItem.__init__(self, req_item_name, no_req_item_msg)
        self._contents = contents if contents else []
        self._search_msg = search_msg

    @property
    def contents(self) -> list:
        return self._contents

    @property
    def search_msg(self) -> str:
        if self._search_msg:
            return self._search_msg
        else:
            output_list = [
                f"\nIn the {self._name} you find:",
            ]
            for item in self._contents:
                output_list.append(f"- {item.name}")
            output_list.append("\n")
            return "\n".join(output_list)

    def empty(self) -> None:
        self._contents = []


class Interaction(MayRequireItem):
    def __init__(
        self,
        reward: Item,
        interact_msg: str,
        depleted_msg: str,
        n_uses: int = 1,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ):
        super().__init__(req_item_name, no_req_item_msg)
        self._reward = reward
        self._n_uses = n_uses
        self._interact_msg = interact_msg
        self._depleted_msg = depleted_msg

    @property
    def reward(self) -> Item:
        return self._reward

    @property
    def is_allowed(self) -> bool:
        return self._n_uses > 0

    def use(self) -> None:
        self._n_uses -= 1

    @property
    def interact_msg(self) -> str:
        return self._interact_msg

    @property
    def depleted_msg(self) -> str:
        return self._depleted_msg


class Connection(MayRequireItem):
    def __init__(
        self,
        next_room: str,
        req_item_name: str = None,
        no_req_item_msg: str = None,
    ) -> None:
        super().__init__(req_item_name, no_req_item_msg)
        self._next_room = next_room

    @property
    def next_room(self) -> str:
        return self._next_room

    def open(self) -> None:
        self._req_item_name = None


class Enemy(NamedObject):
    def __init__(
        self,
        name: str,
        hp: int = DEFAULT_ENEMY_HP,
        atk: int = DEFAULT_ENEMY_ATK,
        defence: int = DEFAULT_ENEMY_DEF,
    ) -> None:
        super().__init__(name)
        self._hp = hp
        self._atk = atk
        self._defence = defence

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def atk(self) -> int:
        return self._atk

    def take_dmg(self, dmg: int) -> None:
        dmg_taken = dmg - self._defence
        print(f"\nThe {self._name} took {dmg_taken} damage!")
        self._hp -= dmg_taken
        if self._hp < 0:
            print(f"The {self._name} died!")

    @property
    def is_dead(self) -> bool:
        return self._hp < 1


class Room(NamedObject):
    def __init__(
        self,
        name: str,
        introduction: str,
        description: str,
        returnal: str,
        connections: dict,
        containers: dict = None,
        interactables: dict = None,
        items: dict = None,
        enemies: dict = None,
        explored: bool = None,
    ) -> None:
        super().__init__(name)
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._connections = connections
        self._containers = containers if containers else {}
        self._interactables = interactables if interactables else {}
        self._items = items if items else {}
        self._enemies = enemies if enemies else {}
        self._explored = explored if explored else False

    @property
    def entry_msg(self) -> str:
        if self._explored:
            return self._returnal
        else:
            return self._introduction

    @property
    def items(self) -> dict:
        return self._items

    @property
    def item_names(self) -> list:
        return list(self._items.keys())

    @property
    def item_list(self) -> list:
        return [item for item in self._items.values()]

    @property
    def item_descriptions(self) -> str:
        if self._items:
            desc_intro = "There are some items in the room:\n"
            item_descs = [item.room_desc for item in self.item_list]
            item_descs[0] = item_descs[0].capitalize()
            return desc_intro + ",\n".join(item_descs) + ".\n"
        else:
            return "There are no items in the room.\n"

    @property
    def total_decription(self) -> str:
        return "\n".join((self._description, self.item_descriptions))

    def mark_as_explored(self) -> None:
        self._explored = True

    @property
    def enemies(self) -> dict:
        return self._enemies

    @property
    def enemy_names(self) -> list:
        return list(self._enemies.keys())

    @property
    def connections(self) -> dict:
        return self._connections

    @property
    def connection_names(self) -> list:
        return list(self._connections.keys())

    @property
    def containers(self) -> dict:
        return self._containers

    @property
    def container_names(self) -> list:
        return list(self._containers.keys())

    @property
    def interactables(self) -> dict:
        return self._interactables

    @property
    def interactable_names(self) -> list:
        return list(self._interactables.keys())


class Player:
    def __init__(
        self,
        hp: int = DEFAULT_PLAYER_HP,
        inv: list = None,
        weapon_index: int = None,
        armour_index: int = None,
    ) -> None:
        self._hp = hp
        self._max_hp = DEFAULT_PLAYER_HP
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
    def inv(self) -> list:
        return self._inv

    @property
    def inv_item_names(self) -> list:
        return [item.name for item in self._inv]

    def add_to_inv(self, item: Item) -> None:
        self._inv.append(item)

    @property
    def weapon_index(self) -> int:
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
        if self.has_weapon:
            return self.weapon.atk
        else:
            return DEFAULT_PLAYER_ATK

    @property
    def armour_index(self) -> int:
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
        if self.has_armour:
            return self.armour.defence
        else:
            return DEFAULT_PLAYER_DEF

    def remove_from_inv(self, item: Item) -> None:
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
        if heal_val:
            self._hp = min(self._hp + heal_val, self._max_hp)
        else:
            self._hp = self._max_hp

    def take_dmg(self, dmg: int) -> None:
        if self.has_armour:
            dmg_taken = dmg - self.defence
        else:
            dmg_taken = dmg
        if dmg_taken < 0:
            dmg_taken = 0
        print(f"You took {dmg_taken} damage!")
        self._hp -= dmg_taken
        if self._hp < 0:
            print("You died!")
