import json
import pathlib
import sys


def execute_tool(tool_call):
    function_name: str = tool_call.function.name
    args = tool_call.function.arguments
    args_dict = json.loads(args)
    tool_result = tool_map.get(function_name)(**args_dict)
    print(f"tool_result: {tool_result}", file=sys.stderr)
    return tool_result


def read_file(file_path: str):
    path = pathlib.Path(file_path)
    file = open(path)
    content = file.read()
    file.close()
    return content


tool_map: dict = {"Read": read_file}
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
    }
]
