import shlex
import argparse
import subprocess


def execute_bash(command: str):
    args_list = shlex.split(command)
    command_output = subprocess.run(args_list)
    return command_output


if __name__ == "__main__":
    command = input("Enter Command: ")
    execute_bash(command)
