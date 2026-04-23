import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")





    for _ in range(20):
        response, function_responses = generate_content(client, messages, args.verbose)

        for candidate in response.candidates:
            messages.append(candidate.content)

        if not response.function_calls:
            print("Final response:")
            print(response.text)
            break

        messages.append(types.Content(role="user", parts=function_responses))

            









def generate_content(client, messages, verbose):
    function_responses = []
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
    )

    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")

    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if not response.function_calls:
        return response, function_responses
    else:


        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")

            function_call_result = call_function(function_call, verbose)
            if not function_call_result.parts:
                raise Exception(f"parts list is empty")
            if not function_call_result.parts[0].function_response:
                raise Exception(f"fucntionreposne is not an object")
            if not function_call_result.parts[0].function_response.response:
                raise Exception(f"funciton result is empty")

            function_responses.append(function_call_result.parts[0])
            
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        return response, function_responses



if __name__ == "__main__":
    main()
