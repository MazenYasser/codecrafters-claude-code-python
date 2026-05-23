import json
import pathlib
import os
import sys
import argparse
import shlex
import subprocess


def execute_tool(tool_call):
    try:
        function_name: str = tool_call.function.name
        args = tool_call.function.arguments
        args_dict = json.loads(args)
        tool_result = tool_map.get(function_name)(**args_dict)
        print(f"tool_result: {tool_result}", file=sys.stderr)
        return tool_result
    except Exception as e:
        print(f"Error executing tool: {function_name} --> {e}")
        raise e


def read_file(file_path: str):
    try:
        path = pathlib.Path(file_path)
        file = open(path)
        content = file.read()
        file.close()
        return content
    except Exception as e:
        print(f"Error during read_file: {e}", file=sys.stderr)
        raise e


def write_file(file_path: str, content: str):
    try:
        path = pathlib.Path(file_path)
        if not os.path.exists(path):
            path.parent.mkdir(mode=666, parents=True, exist_ok=True)
        file = open(path, mode="w")
        file.write(content)
        file.close()
        return content
    except Exception as e:
        print(f"Error during write_file: {e}")
        raise e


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


tool_map: dict = {"Read": read_file, "Write": write_file, "Bash": execute_bash}
tool_definitions: list = [
    {
        "type": "function",
        "function": {
            "name": "Read",
            "description": "Read and return the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path pointing to the file to be read",
                    }
                },
                "required": ["file_path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "Write",
            "description": "Write content to a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "The path pointing to the file to write content in",
                    },
                    "content": {
                        "type": "string",
                        "description": "The content to write into the file",
                    },
                },
                "required": ["file_path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "Bash",
            "description": "Execute a shell command through Bash",
            "parameters": {
                "type": "object",
                "required": ["command"],
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The bash command to execute",
                    }
                },
            },
        },
    },
]
