import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function
def main():
    #print("Hello from valamour!")
    print("CWD:", os.getcwd())
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]
    

    
    for _ in range(20):
        function_results = []
        response = client.models.generate_content(
            model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(
                system_instruction=system_prompt, tools=[available_functions]))
        #print("FUNCTION CALLS:", response.function_calls)
        #print("TEXT:", response.text)
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        if response.function_calls:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                if function_call_result.parts == []:
                    raise Exception ("no .parts was found")
                if function_call_result.parts[0].function_response == None:
                    raise Exception ("no .parts[0].function_response was found")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception ("no .parts[0].function_response.response was found")
                else:
                    function_results.append(function_call_result.parts[0])
                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}") 
        else:

            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                print(response.text)
            else:
                #print("Response:")
                print(response.text)
            return
        messages.append(types.Content(role="user", parts=function_results))
    print("Exhausted permitted number of iterations. Sorry.")


if __name__ == "__main__":
        main()

    
