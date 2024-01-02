from pytest import raises
import builtins
from functions.command_getters import get_player_command, get_combat_command
from classes.errors import InvalidCommandError


def test_get_player_command(monkeypatch) -> None:
    def wrong_input(*args) -> str:
        return "abc"

    def valid_input(*args) -> str:
        return "look around"

    def combat_only_input(*args) -> str:
        return "attack"

    monkeypatch.setattr(builtins, "input", wrong_input)
    with raises(InvalidCommandError):
        get_player_command()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_player_command() == valid_input()

    monkeypatch.setattr(builtins, "input", combat_only_input)
    with raises(InvalidCommandError):
        get_player_command()
    return


def test_get_combat_command(monkeypatch) -> None:
    def wrong_input(*args) -> str:
        return "abc"

    def valid_input(*args) -> str:
        return "enemies"

    def non_combat_only_input(*args) -> str:
        return "search"

    monkeypatch.setattr(builtins, "input", wrong_input)
    with raises(InvalidCommandError):
        get_combat_command()

    monkeypatch.setattr(builtins, "input", valid_input)
    assert get_combat_command() == valid_input()

    monkeypatch.setattr(builtins, "input", non_combat_only_input)
    with raises(InvalidCommandError):
        get_combat_command()
    return
