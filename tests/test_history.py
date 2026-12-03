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
    """
    Test Case: Simulates going up to a command used previously in the shell session.

    NOTE: This test case is made redundant from the series of tests done in the 
    test_history_navigation function below, but am keeping this test here for now 
    for learning purposes.
    """
    memory = InMemoryHistory()
    memory.append_string("echo hello")
    memory.append_string("echo goodbye")

    session = Main.create_session(memory)
    threading.Timer(0.05, mock_input.send_text, args=(f"{UP}{ENTER}",)).start()
    result = session.prompt("$ ")
    assert result == "echo goodbye"


def test_history_up_up(mock_input):
    """
    Test Case: Simulates going up to a command used previously in the shell session.

    NOTE: This test case is made redundant from the series of tests done in the 
    test_history_navigation function below, but am keeping this test here for now 
    for learning purposes.
    """
    memory = InMemoryHistory()
    memory.append_string("echo hello")
    memory.append_string("echo goodbye")

    session = Main.create_session(memory)
    threading.Timer(0.05, mock_input.send_text, args=(f"{UP}{UP}{ENTER}",)).start()
    result = session.prompt("$ ")
    assert result == "echo hello"


def test_history_up_execute_command(mock_input):
    """
    Test Case: Simulates going back to a previously used command in the shell
    session and executing it.
    """
    memory = InMemoryHistory()
    memory.append_string("echo hello")
    memory.append_string("echo goodbye")

    session = Main.create_session(memory)
    threading.Timer(0.05, mock_input.send_text, args=(f"{UP}{ENTER}",)).start()
    command = Main.Command(session.prompt("$ "))
    result = Main.echo_helper(command)
    assert result == "goodbye"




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
    """
    A series of test cases that simulates going to previous and new commands used from
    within the history of the shell session.
    """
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
        result = session.prompt("$ ")
    assert result == expected
