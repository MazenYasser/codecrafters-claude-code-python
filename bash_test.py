import shlex
import subprocess


def execute_bash(command: str):
    args_list = shlex.split(command)
    command_output = subprocess.run(args_list, capture_output=True)
    print(f"command_output stderr: {command_output.stderr}")
    print(f"command_output stdout: {command_output.stdout}")
    return command_output.stdout


if __name__ == "__main__":
    command = input("Enter Command: ")
    print(execute_bash(command))
