class Item:
    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name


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
        enemies: dict = None,
        explored: bool = None,
    ) -> None:
        self._name = name
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._connections = connections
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


class Player:
    MAX_HP = 10

    def __init__(
        self,
        health: int = 10,
        inventory: list = None,
        weapon: Weapon = Weapon("unarmed", 1),
        armour: Armour = Armour("unarmoured", 0),
    ) -> None:
        self._health = health
        self._inventory = inventory if inventory else []
        self._weapon = weapon
        self._armour = armour

    @property
    def inv(self) -> list:
        return self._inventory
