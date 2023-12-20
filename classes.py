class NamedObject:
    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name


class Item(NamedObject):
    def __init__(self, name: str) -> None:
        super().__init__(name)


class Weapon(Item):
    def __init__(self, name: str, attack_power: int) -> None:
        super().__init__(name)
        self._atk = attack_power

    @property
    def atk(self) -> int:
        return self._atk


class Armour(Item):
    def __init__(self, name: str, defence: int) -> None:
        super().__init__(name)
        self._defence = defence

    @property
    def defence(self) -> int:
        return self._defence


class MayRequireItem:
    def __init__(self, req_item: Item = None, no_req_item_msg: str = None):
        self._req_item = req_item
        self._no_req_item_msg = no_req_item_msg

    @property
    def req_item(self) -> Item:
        return self._req_item

    @property
    def no_req_item_msg(self) -> str:
        return self._no_req_item_msg


class Container(NamedObject, MayRequireItem):
    def __init__(
        self,
        name: str,
        contents: list = None,
        search_msg: str = None,
        req_item: Item = None,
        no_req_item_msg: str = None,
    ) -> None:
        # the search message is None by default
        # to allow using the default search message instead
        NamedObject.__init__(self, name)
        MayRequireItem.__init__(self, req_item, no_req_item_msg)
        self._contents = contents if contents else []
        self._search_msg = search_msg

    @property
    def contents(self) -> list:
        return self._contents

    @property
    def search_msg(self) -> str:
        return self._search_msg

    def empty(self) -> None:
        self._contents = []


class Interaction:
    def __init__(
        self, reward: Item, allowed_n: int = 1, req_item: Item = None
    ) -> None:
        self._reward = reward
        self._allowed_n = allowed_n
        self._req_item = req_item

    @property
    def reward(self) -> Item:
        return self._reward

    @property
    def req_item(self) -> Item:
        return self._req_item

    @property
    def is_allowed(self) -> bool:
        return self._allowed_n > 0

    def use(self) -> None:
        self._allowed_n -= 1


class Connection:
    def __init__(
        self,
        next_room: str,
        req_item: Item = None,
        no_req_item_msg: str = None,
    ) -> None:
        self._next_room = next_room
        self._req_item = req_item
        self._no_req_item_msg = no_req_item_msg

    @property
    def next_room(self) -> str:
        return self._next_room

    @property
    def req_item(self) -> list:
        return self._req_item

    @property
    def no_req_item_msg(self) -> str:
        return self._no_req_item_msg


class Room:
    def __init__(
        self,
        name: str,
        introduction: str,
        description: str,
        returnal: str,
        connections: dict,
        containers: dict = None,
        interactables: dict = None,
        enemies: dict = None,
        explored: bool = None,
    ) -> None:
        self._name = name
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._connections = connections
        self._containers = containers if containers else {}
        self._interactables = interactables if interactables else {}
        self._enemies = enemies if enemies else {}
        self._explored = explored if explored else False

    @property
    def name(self) -> str:
        return self._name

    @property
    def introduction(self) -> str:
        return self._introduction

    @property
    def description(self) -> str:
        return self._description

    def mark_as_explored(self) -> None:
        self._explored = True

    @property
    def is_explored(self) -> bool:
        return self._explored

    @property
    def returnal(self) -> str:
        return self._returnal

    @property
    def has_enemies(self) -> bool:
        return bool(self._enemies)

    @property
    def connections(self) -> dict:
        return self._connections

    @property
    def connection_names(self) -> list:
        return self._connections.keys()

    @property
    def containers(self) -> dict:
        return self._containers

    @property
    def container_names(self) -> list:
        return self._containers.keys()

    @property
    def interactables(self) -> dict:
        return self._interactables

    @property
    def interactable_names(self) -> list:
        return self._interactables.keys()


class Player:
    MAX_HP = 100

    def __init__(
        self,
        hp: int = MAX_HP,
        inv: list = None,
        weapon: Weapon = Weapon("unarmed", 1),
        armour: Armour = Armour("unarmoured", 0),
    ) -> None:
        self._hp = hp
        self._inv = inv if inv else []
        self._weapon = weapon
        self._armour = armour

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def is_alive(self) -> bool:
        return self._hp > 0

    @property
    def inv(self) -> list:
        return self._inv

    def add_to_inv(self, item: Item) -> None:
        self._inv.append(item)

    @property
    def weapon(self) -> Weapon:
        return self._weapon

    @property
    def armour(self) -> Armour:
        return self._armour

    def take_dmg(self, dmg) -> None:
        dmg_taken = dmg - self._armour.defence
        if dmg_taken < 0:
            dmg_taken = 0
        print(f"You took {dmg_taken} damage!")
        self._hp -= dmg_taken
        if self._hp < 0:
            print("You died!")
