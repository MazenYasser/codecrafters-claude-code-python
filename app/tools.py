import json
import pathlib
import sys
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
        error_message = f"Error executing tool: {function_name} --> {e}"
        print(error_message, file=sys.stderr)
        return error_message


def read_file(file_path: str):
    try:
        path = pathlib.Path(file_path)
        content = path.read_text()
        return content
    except Exception as e:
        error_message = f"Error during read_file: {e}"
        print(error_message, file=sys.stderr)
        return error_message


def write_file(file_path: str, content: str):
    try:
        path = pathlib.Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        return content
    except Exception as e:
        error_message = f"Error during write_file: {e}"
        print(error_message, file=sys.stderr)
        return error_message


def execute_bash(command: str):
    args_list = shlex.split(command)
    try:
        command_output = subprocess.run(
            args_list, capture_output=True, text=True, timeout=60
        )
        return (
            str(
                f"Command output: {command_output.stdout}, returncode: {command_output.returncode}"
            )
            if command_output.returncode == 0
            else str(
                f" Command output: {command_output.stderr}, returncode: {command_output.returncode}"
            )
        )
    except Exception as e:
        error_message = f"Error executing bash command: {e}"
        print(error_message, file=sys.stderr)
        return error_message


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
