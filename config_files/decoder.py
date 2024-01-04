"""The game's JSON decoder."""

from json import JSONDecoder
from classes.item_classes import Item, Weapon, Armour, HealingItem
from classes.dungeon_content_classes import (
    Container,
    Interaction,
    Connection,
    Room,
    ExitRoom,
)
from classes.character_classes import Enemy, Player


class GameStateDecoder(JSONDecoder):
    """Decoder used to load game config/save JSON files."""

    def __init__(self, *args, **kwargs) -> None:
        JSONDecoder.__init__(
            self, object_hook=self.object_hook, *args, **kwargs
        )
        return

    def object_hook(self, obj):
        if "_type" not in obj:
            return obj
        type = obj["_type"]
        match type:
            case "Item":
                return Item(
                    obj["_name"],
                    obj["_item_desc"],
                    obj["_placement_desc"],
                    obj["_n_uses"],
                    obj["_use_term"],
                    obj["_use_term_is_countable"],
                    obj["_use_msg"],
                    obj["_depleted_msg"],
                )
            case "Weapon":
                return Weapon(
                    obj["_name"],
                    obj["_atk"],
                    obj["_item_desc"],
                    obj["_placement_desc"],
                    obj["_n_uses"],
                    obj["_use_term"],
                    obj["_use_term_is_countable"],
                    obj["_use_msg"],
                    obj["_depleted_msg"],
                )
            case "Armour":
                return Armour(
                    obj["_name"],
                    obj["_defence"],
                    obj["_item_desc"],
                    obj["_placement_desc"],
                    obj["_n_uses"],
                    obj["_use_term"],
                    obj["_use_term_is_countable"],
                    obj["_use_msg"],
                    obj["_depleted_msg"],
                )
            case "HealingItem":
                return HealingItem(
                    obj["_name"],
                    obj["_heal_val"],
                    obj["_n_uses"],
                    obj["_use_term"],
                    obj["_use_term_is_countable"],
                    obj["_use_msg"],
                    obj["_depleted_msg"],
                    obj["_item_desc"],
                    obj["_placement_desc"],
                )
            case "Container":
                return Container(
                    obj["_name"],
                    obj["_contents"],
                    obj["_search_msg"],
                    obj["_req_item_names"],
                    obj["_no_req_item_msg"],
                )
            case "Interaction":
                return Interaction(
                    obj["_reward"],
                    obj["_interact_msg"],
                    obj["_depleted_msg"],
                    obj["_req_item_names"],
                    obj["_no_req_item_msg"],
                    obj["_n_uses"],
                )
            case "Connection":
                return Connection(
                    obj["_next_room_name"],
                    obj["_req_item_names"],
                    obj["_no_req_item_msg"],
                    obj["_unlock_msg"],
                )
            case "Enemy":
                return Enemy(
                    obj["_name"],
                    obj["_hp"],
                    obj["_max_hp"],
                    obj["_atk"],
                    obj["_defence"],
                    obj["_attack_msg"],
                    obj["_death_msg"],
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
                    obj["_combat_msg"],
                    obj["_explored"],
                )
            case "ExitRoom":
                return ExitRoom(
                    obj["_name"],
                    obj["_end_msg"],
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
