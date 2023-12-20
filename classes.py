class Room:
    def __init__(
        self,
        name: str,
        introduction: str,
        description: str,
        returnal: str,
        connections: dict,
        enemies: list = None,
        explored: bool = None,
    ) -> None:
        self._name = name
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._connections = connections
        self._enemies = enemies if enemies else []
        self._explored = explored if explored else False

    def name(self) -> str:
        return self._name

    def introduction(self) -> str:
        return self._introduction

    def description(self) -> str:
        return self._description

    def mark_as_explored(self) -> None:
        self._explored = True

    def is_explored(self) -> bool:
        return self._explored

    def returnal(self) -> str:
        return self._returnal

    def has_enemies(self) -> bool:
        return bool(self._enemies)

    def connections(self) -> dict:
        return self._connections


class Connection:
    def __init__(
        self, name: str, next_room: Room, req_items: list = None
    ) -> None:
        self._name = name
        self._next_room = next_room
        self._req_items = req_items if req_items else []

    def name(self) -> str:
        return self._name

    def next_room(self) -> Room:
        return self._next_room

    def req_items(self) -> list:
        return self._req_items
