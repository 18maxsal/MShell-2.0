import shutil
import subprocess
import os
from pathlib import Path
from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory

"""
STANDARD ANSI ESCAPE SEQUENCES:
- UP ARROW: '\\x1b[A'
- DOWN ARROW: '\\x1b[B'
- RIGHT ARROW: '\\x1b[C'
- LEFT ARROW: '\\x1b[D'
- ENTER/SUBMIT: '\\r' or '\\n'
"""



class Command:

    def __init__(self, command: str, is_redirected: bool = False, is_redirected_error: bool = False, 
                 is_redirected_append: bool = False, is_redirected_append_error: bool = False):
        # command = command.split(" ")
        self.is_redirected = is_redirected
        self.is_redirected_error = is_redirected_error
        self.is_redirected_append = is_redirected_append
        self.is_redirected_append_error = is_redirected_append_error

        self.sub_commands = [] # Only used when the command contains a pipeline symbol
        command = self.string_parser(command)
        # print(command)
        if command:
            self.command = command[0]
            self.args = command[1:]
        else:
            self.command = ""
            self.args = []

        # self.find_redirects()

    def string_parser(self, command: str) -> list[str]:
        # print(command)
        curr_index = 0
        to_return  = []
        length = len(command)
        token = ""
        while curr_index < length:
            if command[curr_index] == "\"" or command[curr_index] == "\'":
                literal = command[curr_index]
                curr_index += 1
                while curr_index < length and command[curr_index] != literal:
                    if command[curr_index] == "\\":
                        if curr_index + 1 < length and command[curr_index + 1] == "\"":
                            curr_index += 1
                        elif curr_index + 1 < length and command[curr_index + 1] == "\\":
                            curr_index += 1
                    #         token += command[curr_index]
                    #     else:
                    #         token += command[curr_index]
                    # else:
                    #     token += command[curr_index]
                    token += command[curr_index]
                    curr_index += 1
            elif command[curr_index] == "\\":
                curr_index += 1
                if curr_index < length:
                    token += command[curr_index]
            
            elif command[curr_index] in SPECIAL_SYMBOLS:
                if command[curr_index] == ">" or command[curr_index] == "1>":
                    self.is_redirected = True

            elif command[curr_index] != " ":
                token += command[curr_index]

            else:
                if token:
                    to_return.append(token)
                token = ""
            curr_index += 1
        if token:
            to_return.append(token)
        return to_return




        # if "\"" in command:
        #     command = command.split("\"")
        # else:
        #     command = command.split(" ")

        # print(command)
        # to_return = []
        # for token in command:
        #     if token and token != " ":
        #         to_return.append(token)
        # # print(to_return)
        # if to_return:
        #     to_return[0] = to_return[0].strip()
        # print(to_return)
        # return to_return

    def find_redirects(self) -> None:
        pass
        # new_args_list = []

        # for arg in self.args:
        #     if arg == ">":
        #         self.is_redirected = True
        #     else:
        #         new_args_list.append(arg)

        

    def pipeline_parser(self):
        pass


BUILT_INS = ["exit", "echo", "type", "pwd", "cd", "history", "cat"]
SPECIAL_SYMBOLS = [">", "1>"]

def echo_helper(command: Command) -> str | None:
    return " ".join(command.args).strip()

def type_helper(command: Command) -> str | None:
    
    if command.args[0] in BUILT_INS:
        return f"{command.args[0]} is a shell builtin"
    else:

        is_path = shutil.which(command.args[0])
        if is_path:
            return f"{command.args[0]} is {is_path}"
        else:
            return f"{command.args[0]}: not found"

def run_external_command(command: Command) -> bool:
    path = shutil.which(command.command)

    if not path:
        return False

    else:
        subprocess.run([path, *command.args])
    return True


def pwd_helper() -> str:
    return Path.cwd()

def change_directory(command: Command) -> str | None:

    # print(command.args)

    # Takes user to home directory
    if command.args[0] == "~":
        os.chdir(Path.home())

    path = os.path.realpath(command.args[0])

    # Handles absolute and relative paths
    if os.path.exists(path):
        os.chdir(path)

    # Handles invalid input
    else:
        print(f"cd: {path}: No such file or directory")

    return

def cat(command: Command) -> str | None:
    to_return = ""

    with open(command.args[0], "r", encoding="utf-8") as file:
        for line in file:
            to_return += line
    return to_return


def print_history(command: Command, memory: InMemoryHistory) -> None:
    current_memory = memory.get_strings()
    if len(command.args) > 0:
        start = len(current_memory) - int(command.args[0])
        for i in range(start, len(current_memory)):
            print(f"    {i + 1} {current_memory[i]}")

    else:
        for i in range(len(current_memory)):
            print(f"    {i + 1} {current_memory[i]}")
    

def create_session(memory, input=None, output=None):
    session = PromptSession(history=memory, 
                            input=input,
                            output=output)
    return session


def main():
    # print("Hello")
    memory = InMemoryHistory()
    # session = PromptSession(
    #     history=memory
    # )
    session = create_session(memory=memory)


    # The main Read-Eval-Print-Loop (i.e. REPL)
    while True:
        # command = session.prompt("$ ")
        result = ""
        command = Command(session.prompt("$ "))
        # print(command.is_redirected)
        if command.command == "echo":
            result = echo_helper(command)
            if result and not command.is_redirected:
                print(result)
        elif command.command == "type":
            result = type_helper(command)
            print(result)
        elif command.command == "pwd":
            result = pwd_helper()
            print(result)
        # if command.command == "exit":
        elif command.command == "cd":
            change_directory(command)
        elif command.command == "history":
            print_history(command, memory)
        elif command.command == "cat":
            result = cat(command)
            print(result)
        elif command.command == "exit":
            break
        # print(type(command.command))
        # print(f"command: {command.command}, args: {command.args}")
        else:
            is_external = run_external_command(command)
            if not is_external:
                print(f"{command.command}: command not found")
        # print(f"Given command: {command.command}")
        # break
        if result and command.is_redirected:
            pass


if __name__ == "__main__":
    main()