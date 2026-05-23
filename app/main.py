import argparse
import os
import sys
from .tools import execute_tool, tool_definitions

from openai import OpenAI

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")
MAX_TURNS = 50


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()
    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    messages = [{"role": "user", "content": args.p}]

    current_turn = 0
    while current_turn <= MAX_TURNS:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools=tool_definitions,
        )

        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")

        messages.append(chat.choices[0].message.model_dump(exclude_none=True))

        tool_calls = chat.choices[0].message.tool_calls
        if not tool_calls:
            print(chat.choices[0].message.content)
            break
        else:
            for tool_call in tool_calls:
                result = execute_tool(tool_call)
                print(f"result: {result}", file=sys.stderr)
                messages.append(
                    {"role": "tool", "tool_call_id": tool_call.id, "content": result}
                )
        current_turn += 1


if __name__ == "__main__":
    main()
