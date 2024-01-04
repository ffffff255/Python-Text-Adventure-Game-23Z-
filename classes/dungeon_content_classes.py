"""Classes for dungeon rooms and their non-Item contents."""

from .fundamental_classes import (
    NamedObject,
    MayHaveLimitedUses,
    MayRequireItems,
)
from .item_classes import Item
from .character_classes import Enemy


class Container(NamedObject, MayRequireItems):
    """Object that contains items and can be searched by the player.

    Searching it moves its contents to the player's inventory.

    Args:
        name: The container's name.
        contents: List of items to be added to the player's inventory.
            Gets emptied after the player successfully searches the container.
        search_msg: Message describing the player's search of the container.
            Defaults to an empty string, which causes the search_msg
            property to return a default message consisting of the container's
            name and a list of its non-hidden contents.
        req_item_names: List of names of items required to open the container.
            Defaults to an empty list. Gets emptied after unlocking the object.
        no_req_item_msg: Message to be shown when the player tries to search
            the container without the required items.
            Defaults to an empty string, which means the default error message
            of MissingReqItemError will be used instead
            ("\\nYou don't have the required item!").
    """

    def __init__(
        self,
        name: str,
        contents: list[Item],
        search_msg: str = "",
        req_item_names: list[str] = None,
        no_req_item_msg: str = "",
    ) -> None:
        self._type = "Container"
        NamedObject.__init__(self, name)
        self._contents = contents
        self._search_msg = search_msg
        MayRequireItems.__init__(self, req_item_names, no_req_item_msg)
        return

    @property
    def contents(self) -> list[Item]:
        """Items contained by the container."""
        return self._contents

    @property
    def search_msg(self) -> str:
        """String describing the player's search of the object.

        Doesn't show hidden items (items with names that start with _)
        """
        if self._search_msg == "":
            output_list = [
                f"\nIn the {self._name} you find:",
            ]
            for item in self._contents:
                if item.name[0] != "_":
                    output_list.append(f"- {item}")
            return "\n".join(output_list)
        return self._search_msg

    def empty(self) -> None:
        """Empty the container."""
        self._contents = []
        return

    @property
    def is_empty(self) -> bool:
        return len(self._contents) == 0


class Interaction(MayRequireItems, MayHaveLimitedUses):
    """Object that can be interacted with to receive a reward.

    Args:
        reward: List of items given to the player upon successful interaction.
            Doesn't get emptied.
        interact_msg: String describing the player's interaction.
        depleted_msg: String describing the object's lack of remaining uses.
        req_item_names: List of names of items required to open the container.
            Defaults to an empty list. Doesn't get emptied.
        no_req_item_msg: Message to be shown when the player tries to interact
            with the object without the required items.
            Defaults to an empty string, which means the default error message
            of MissingReqItemError will be used instead
            ("\\nYou don't have the required item!").
        n_uses: Number of remaining uses. None value means unlimited uses.
    """

    def __init__(
        self,
        reward: list[Item],
        interact_msg: str,
        depleted_msg: str,
        req_item_names: list[str] = None,
        no_req_item_msg: str = "",
        n_uses: int | None = 1,
    ) -> None:
        self._type = "Interaction"
        self._reward = reward
        self._interact_msg = interact_msg
        MayRequireItems.__init__(self, req_item_names, no_req_item_msg)
        MayHaveLimitedUses.__init__(self, n_uses, depleted_msg)
        return

    @property
    def reward(self) -> list[Item]:
        """Items given to the player upon interaction."""
        return self._reward

    def use(self) -> str:
        """Reduce remaining uses by 1 and return a use message."""
        if self.has_limited_uses:
            self._n_uses -= 1
        return self._interact_msg


class Connection(MayRequireItems):
    """Object that serves as a link between two rooms.

    Targeting it with the "move" command sets the current room
    to the connection's next room.

    Args:
        next_room_name: Name of the room the connection leads to.
        req_item_names: List of names of items required to move
            through the connection. Defaults to an empty list.
            Gets emptied upon successful movement through it.
        no_req_item_msg: Message to be shown when the player tries to move
            through the connection without the required items.
            Defaults to an empty string, which means the default error message
            of MissingReqItemError will be used instead
            ("\\nYou don't have the required item!").
        unlock_msg: Message that describes the player unlocking the connection.
    """

    def __init__(
        self,
        next_room_name: str,
        req_item_names: list[str] = None,
        no_req_item_msg: str = "",
        unlock_msg: str = "",
    ) -> None:
        self._type = "Connection"
        self._next_room_name = next_room_name
        super().__init__(req_item_names, no_req_item_msg)
        self._unlock_msg = unlock_msg
        return

    @property
    def next_room_name(self) -> str:
        """Name of the room the connection leads to."""
        return self._next_room_name

    @property
    def unlock_msg(self) -> str:
        """Message describing the player's unlocking of the connection."""
        return self._unlock_msg


class Room(NamedObject):
    """Class for dungeon rooms.

    Args:
        name: Name of the room.
        introduction: Message describing the player's entry into the room
            for the first time.
        description: Room description, shown when the player uses the
            "look around" command inside the room.
        returnal: Message describing the player's returnal to the room.
        connections: Connections leading to other rooms from this room.
        containers: Containers inside this room. Defaults to an empty dict.
        interactions: Interactions inside this room. Defaults to an empty dict.
        items: Loose items inside this room. Defaults to an empty dict.
        enemies: Enemies inside this room. Defaults to an empty dict.
            If they exist, combat is initiated upon entry.
        combat_msg: Message indicating the start of combat in the room.
            Defaults to an empty string, which means the default combat message
            will be printed instead ("\\nYou entered combat!).
            None value hides the message from the player.
        explored: Boolean noting if the room's already been explored
            (set to True when the player leaves the room).
    """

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
        combat_msg: str | None = "",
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
        self._combat_msg = combat_msg
        self._explored = explored
        return

    @property
    def entry_msg(self) -> str:
        """String describing the player's entry into the room.

        Returns different values depending on whether the
        player has already been in the room and left it or not.
        """
        if self._explored:
            return self._returnal
        else:
            return self._introduction

    @property
    def combat_msg(self) -> str | None:
        """String indicating the start of combat in the room.

        None value hides the message from the player.
        """
        DEFAULT_MSG = "\nYou entered combat!"
        if self._combat_msg == "":
            return DEFAULT_MSG
        return self._combat_msg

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
        return

    @property
    def item_placement_descriptions(self) -> str:
        """Description of loose items' placement in the room."""
        if self._items:
            desc_intro = "There are some items in the room:\n"
            place_descs = [item.placement_desc for item in self.item_list]
            place_descs[0] = place_descs[0].capitalize()
            return desc_intro + ",\n".join(place_descs) + "."
        else:
            return "There are no items in the room."

    @property
    def total_decription(self) -> str:
        """Description of both the room and the loose items within it."""
        return "\n".join((self._description, self.item_placement_descriptions))

    @property
    def enemies(self) -> dict[str, Enemy]:
        """Enemies inside the room. If they exist, the player enters combat."""
        return self._enemies

    @property
    def enemy_names(self) -> list[str]:
        return list(self._enemies.keys())

    def remove_enemy(self, enemy_name: str) -> None:
        self._enemies.pop(enemy_name)
        return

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

    def mark_as_explored(self) -> None:
        self._explored = True
        return


class ExitRoom(NamedObject):
    """Class for rooms that serve as the end of the player's journey.

    Args:
        name: Name of the room.
        end_msg: Message to be shown when the player enters this room
            (ending of the game achieved by reaching this room).
    """

    def __init__(self, name: str, end_msg: str) -> None:
        self._type = "ExitRoom"
        super().__init__(name)
        self._end_msg = end_msg
        return

    @property
    def end_msg(self) -> str:
        return self._end_msg
