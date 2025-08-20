import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

def main():
    load_dotenv()
    args = sys.argv[1:]
    verbose = False
    if '--verbose' in args:
        verbose = True
        args.remove('--verbose')
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here"')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)
    if verbose:
        print(f"User prompt: {user_prompt}")
        prompt_tokens = len(user_prompt.split())
        print(f"Prompt tokens: {prompt_tokens}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    generate_content(client, messages, verbose)

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )
    print("Response:")
    print(response.text)
    if verbose:
        response_tokens = len(response.text.split())
        print(f"Response tokens: {response_tokens}")

if __name__ == "__main__":
    main()
