import pytest

from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.input import create_pipe_input
from prompt_toolkit.output import DummyOutput
from app import Main
import threading



UP = "\x1b[A"
DOWN = "\x1b[B"
ENTER = "\r"


def test_history_up(mock_input):
    memory = InMemoryHistory()
    memory.append_string("echo hello")
    memory.append_string("echo goodbye")

    session = Main.create_session(memory)
    threading.Timer(0.2, mock_input.send_text, args=(f"{UP}{ENTER}",)).start()
    # mock_input.send_text(f"{UP}\n")
    result = session.prompt("$ ")
    assert result == "echo goodbye"


def test_history_up_up(mock_input):
    memory = InMemoryHistory()
    memory.append_string("echo hello")
    memory.append_string("echo goodbye")

    session = Main.create_session(memory)
    threading.Timer(0.2, mock_input.send_text, args=(f"{UP}{UP}{ENTER}",)).start()
    # mock_input.send_text(f"{UP}\n")
    result = session.prompt("$ ")
    assert result == "echo hello"

@pytest.mark.parametrize(
    "keys, expected",
    [
        (UP, "pwd"), 
        (UP + UP, "echo hello"), 
        (UP + UP + DOWN, "pwd"), 
        (UP + DOWN, "")
    ],
    ids=[
        "up_recalls_latest_command",
        "up_twice_recalls_older_commands",
        "down_arrow_brings_newer_commands",
        "down_returns_empty_prompt"
    ],
)
def test_history_navigation(keys, expected):
    history = InMemoryHistory()
    history.append_string("echo hello")
    history.append_string("pwd")

    with create_pipe_input() as pipe_input:
        session = PromptSession(
            history= history,
            input= pipe_input, 
            output= DummyOutput(),
        )
        threading.Timer(0.05, pipe_input.send_text, args=(f"{keys}{ENTER}",)).start()
        # pipe_input.send_text(keys + ENTER)
        result = session.prompt("$ ")
    assert result == expected
