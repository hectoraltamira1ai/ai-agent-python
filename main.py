import os
import argparse
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from prompts import system_prompt
from call_function import available_functions, call_function 

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    api_key = os.environ.get("API_KEY")
    client = genai.Client(api_key=api_key)

    # Initial conversation history
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    try:
        # 1. Wrap the logic in a loop (limited to 20 iterations)
        for i in range(20):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                    temperature=0
                )
            )

            # 2. Add model "candidates" to conversation history
            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)

            # List to store results of function calls in THIS turn
            function_responses = []

            # 3. Handle function calls
            # Check the first part of the first candidate for function calls
            if response.candidates[0].content.parts[0].function_call:
                for part in response.candidates[0].content.parts:
                    if part.function_call:
                        function_call_result = call_function(part.function_call, verbose=args.verbose)
                        
                        # Validation as required by previous assignments
                        if not function_call_result.parts:
                            raise Exception("Function call result parts are empty")
                        
                        res_part = function_call_result.parts[0]
                        if not res_part.function_response:
                            raise Exception("Function response is None")
                        
                        # Add the result part to our list for this turn
                        function_responses.append(res_part)

                # 4. Append function results back to messages with role "user"
                if function_responses:
                    messages.append(types.Content(role="user", parts=function_responses))
            
            else:
                # 5. Final response: No more function calls, print text and exit loop
                print(f"\nFinal response:\n{response.text}")
                return

        # 6. Handle iteration limit reached
        print("Error: Maximum iterations reached without a final response.")
        exit(1)

    except Exception as e:
        print(f"Error: {e}")
        exit(1)

if __name__ == "__main__":
    main()
