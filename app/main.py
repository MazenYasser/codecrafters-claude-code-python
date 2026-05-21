import argparse
import os
import sys
import pathlib
import json

from openai import OpenAI

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def read_file(file_path: str):
    path = pathlib.Path(file_path)
    file = open(path)
    content = file.read()
    file.close()
    return content


tool_map: dict = {"read_file": read_file}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    chat = client.chat.completions.create(
        model="anthropic/claude-haiku-4.5",
        messages=[{"role": "user", "content": args.p}],
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "read_file",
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
        ],
    )

    if not chat.choices or len(chat.choices) == 0:
        raise RuntimeError("no choices in response")

    tool_calls = chat.choices[0].message.tool_calls
    if tool_calls:
        tool_call = tool_calls[0]

    if not tool_call:
        print(chat.choices[0].message.content)
    else:
        function_name: str = tool_call.function.name
        args = tool_call.function.arguments
        args_dict = json.loads(args)
        tool_result = tool_map.get(function_name)(**args_dict)
        print(tool_result)

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)


if __name__ == "__main__":
    main()
