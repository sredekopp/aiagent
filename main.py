import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info   import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.write_file       import write_file, schema_write_file
from functions.run_python_file  import run_python_file, schema_run_python_file

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    function_name = function_call_part.name
    function_args = function_call_part.args
    
    func_dict = {
        "get_files_info"  : get_files_info,
        "get_file_content": get_file_content,
        "write_file"      : write_file,
        "run_python_file" : run_python_file,
    }

    func = func_dict[function_name]
    if not func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    response = func("./calculator", **function_args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": response},
            )
        ],
    )


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("Usage: main.py <prompt>")
        sys.exit(1)

    verbose = True if "--verbose" in args else False
    if verbose:
        print(f"User prompt: '{args[0]}'")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    # Setup available tools
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )
    
    # Setup system prompt
    system_prompt = """
You are a helpful AI coding agent helping to debug a python program.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories in the current project
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    
    # Setup conversation
    messages = [
        types.Content(role="user", parts=[types.Part(text=args[0])]),
    ]

    try:
        for _ in range(1, 20):
            result = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                ),
            )

            for candidate in result.candidates:
                messages.append(candidate.content)

            if result.function_calls:
                for function_call_part in result.function_calls:
                    function_call_result = call_function(function_call_part, verbose)
                    if not function_call_result.parts[0].function_response.response:
                        raise Exception("Unknown function call response")
                    if verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")

                    # Convert function_call_result to message and add to conversation (messages)
#                    messages.append(types.Content(parts=function_call_result.parts[0].function_response.response["result"], role="user"))
                    
                    messages.append(types.Content(role="user", parts=[types.Part(text=function_call_result.parts[0].function_response.response["result"])]))
            else:
                print(f"Final response:\n{result.text}")
                break  # we're done
    except Exception as e:
        print(f"Error: {e}")

    if verbose:
        print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {result.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()
