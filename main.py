import os
import argparse

from dotenv import load_dotenv
from google import genai
from prompts import system_prompt
from call_function import available_functions, call_function

def main() -> None:
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Load environment variables
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError(
            "GEMINI_API_KEY not found in environment. "
            "Create a .env file with GEMINI_API_KEY='your_api_key_here'."
        )

    client = genai.Client(api_key=api_key)

    # prompt = (
    #     "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    # )

    config = genai.types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
    )

    messages = [genai.types.Content(role="user", parts=[genai.types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=config,
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_calls = response.function_calls

        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")

        function_results = []

        if function_calls:
            for function_call in function_calls:
                print(
                    f"Calling function: {function_call.name}({function_call.args})"
                )

                function_call_result = call_function(
                    function_call,
                    verbose=args.verbose,
                )

                if not function_call_result.parts:
                    raise Exception("Function call returned no parts")
                
                part = function_call_result.parts[0]
                if part.function_response is None:
                    raise Exception("Missing function_response on part")

                if part.function_response.response is None:
                    raise Exception("Missing response on function_response")

                function_results.append(part)

                if args.verbose:
                    print(
                        f"-> {part.function_response.response}"
                    )
            messages.append(genai.types.Content(role="user", parts=function_results))
        else:
            print(response.text)
            break
    else:
        print("Error: Agent reached max iterations")
        exit(1)

if __name__ == "__main__":
    main()
