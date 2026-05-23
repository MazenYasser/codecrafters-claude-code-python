import shlex
import argparse
import subprocess


def execute_bash(command: str):
    args_list = shlex.split(command)
    print(f"Args list from shlex: {args_list}")
    parser = argparse.ArgumentParser()
    for i in range(len(args_list)):
        if args_list[i].startswith("-"):
            parser.add_argument(args_list[i])
        elif args_list[i].startswith("--"):
            parser.add_argument(args_list[i], args_list[i + 1])
        else:
            continue
    parsed_args = parser.parse_args(args_list)
    command_output = subprocess.run(parsed_args)
    return command_output


if __name__ == "__main__":
    command = input("Enter Command: ")
    execute_bash(command)
