from app import Main
import pytest

"""
NOTE: The way these tests are set up does look a little weird but
is due to the command object calling the split string method at the time of 
writing these tests.
"""


def test_command_parser1():
    command = Main.Command("hello world")
    command.command = "hello world"
    result = command.string_parser(command.command)
    assert result == ["hello", "world"]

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



