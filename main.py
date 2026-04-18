from google import genai 
from google.genai import types
import os
import argparse 
from dotenv import load_dotenv

def main():

    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None or len(api_key) == 0:
        raise RuntimeError("please input api key")


    # making the client
    client = genai.Client(api_key=api_key)


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    # lets also havea  --verbose flag
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    # accepts user intput
    args = parser.parse_args()


    # store history
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]



    # call the request function
    generate_content(client, messages,args)

    
def generate_content(client, messages,args):
    response = client.models.generate_content(model="gemini-3.1-flash-lite-preview", contents=messages)

    if response.usage_metadata is None:
        raise RuntimeError("seems like there is no metadata, did you submit a prompt?")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}" )
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print("Response:")
        print(response.text)


    else:
        print("Response:")
        print(response.text)


if __name__ == "__main__":
    main()
