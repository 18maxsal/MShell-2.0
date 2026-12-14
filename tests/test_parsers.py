from app import Main
import pytest

"""
NOTE: The way these tests are set up does look a little weird but
is due to the command object calling the split string method at the time of 
writing these tests.
"""

#TODO: Update testers so that their result refers to command.command 
# and command.arg variables. 

def test_command_parser1():
    command = Main.Command("echo hello world")
    # command.command = "hello world"
    # result = command.string_parser(command.command)
    # assert result == ["echo", "hello", "world"]
    assert command.command == "echo"
    assert command.args == ["hello", "world"]

def test_command_parser2():
    command = Main.Command("hello world")
    command.command = "echo          hello world"
    result = command.string_parser(command.command)
    assert result == ["echo", "hello", "world"]

def test_command_parser3():
    command = Main.Command("echo \"hello world\"")
    command.command = "echo \"hello world\""
    result = command.string_parser(command.command)
    assert result == ["echo", "hello world"]

def test_command_parser4():
    command = Main.Command("echo      \"hello world\"")
    command.command = "echo      \"hello world\""
    result = command.string_parser(command.command)
    assert result == ["echo", "hello world"]

def test_command_parser5():
    command = Main.Command("echo \"hello     world\"")
    command.command = "echo \"hello     world\""
    result = command.string_parser(command.command)
    assert result == ["echo", "hello     world"]

def test_command_parser6():
    command = Main.Command("echo \"hello     world\"")
    command.command = "echo \"hello     world\""
    result = command.string_parser(command.command)
    assert result == ["echo", "hello     world"]

def test_command_parser7():
    command = Main.Command("echo \"hello\"\"world\"")
    command.command = "echo \"hello\"\"world\""
    result = command.string_parser(command.command)
    assert result == ["echo", "helloworld"]

def test_command_parser8():
    command = Main.Command("echo hello\"\"world")
    command.command = "echo hello\"\"world"
    result = command.string_parser(command.command)
    assert result == ["echo", "helloworld"]

def test_command_parser9():
    command = Main.Command("echo \"hello\"world")
    command.command = "echo \"hello\"world"
    result = command.string_parser(command.command)
    assert result == ["echo", "helloworld"]

def test_command_parser10():
    command = Main.Command("echo \'hello     world\'")
    command.command = "echo \'hello     world\'"
    result = command.string_parser(command.command)
    assert result == ["echo", "hello     world"]

def test_command_parser11():
    command = Main.Command("echo \'hello\'\'world\'")
    command.command = "echo \'hello\'\'world\'"
    result = command.string_parser(command.command)
    assert result == ["echo", "helloworld"]

def test_command_parser12():
    command = Main.Command("echo hello\'\'world")
    command.command = "echo hello\'\'world"
    result = command.string_parser(command.command)
    assert result == ["echo", "helloworld"]



@pytest.mark.parametrize(
    "test_command, expected_command, expected_args",
    [
        ("echo hello world", "echo",["hello", "world"]),
        ("echo      hello world", "echo", ["hello", "world"])
    ],
    ids=[
        "normal_command_no_quotes",
        "normal_command_no_quotes_extra_whitespace"
    ],
)
def test_parser_general(test_command: str, expected_command: str, expected_args: list[str]):
    command = Main.Command(test_command)
    assert command.command == expected_command
    assert command.args == expected_args