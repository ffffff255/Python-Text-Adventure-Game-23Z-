class Room:
    def __init__(
        self,
        name: str,
        introduction: str,
        description: str,
        returnal: str,
        explored: bool = None,
        enemies: list = None,
    ) -> None:
        self._name = name
        self._introduction = introduction
        self._description = description
        self._returnal = returnal
        self._explored = explored if explored else False
        self._enemies = enemies if enemies else []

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