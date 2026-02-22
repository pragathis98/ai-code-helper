import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import SYSTEM_PROMPT
from functions.call_functions import get_available_function,call_function
import argparse

def main():

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt",type=str, help="User prompt")
    parser.add_argument("--verbose",action="store_true",help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None :
        raise Exception ("Api Key Not loaded")
    
    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]
    promt_token = 0
    for i in range(20):
        response = client.models.generate_content(model="gemini-2.5-flash",
                                                contents= messages,config=types.GenerateContentConfig(
                                                    tools=[get_available_function()],
                                                    system_instruction=SYSTEM_PROMPT
                                                    )
                                                )
        function_call_list = response.function_calls

        history = response.candidates;

        for candiate in history:
            messages.append(candiate.content)

        if not function_call_list:
            if args.verbose == True:
                print(f"User prompt: {messages}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                print(f"Response: {response.text}")
            else:
                print(response.text)
            break;
        
        if i == 20:
            print("Maximum agent loop iteration reached existing ...")
            exit(1)
        

        for function in function_call_list:
            function_call_result = call_function(function,args.verbose)
            
            if not function_call_result.parts:
                raise Exception("Parts is empty in function_call_result")
            
            if function_call_result.parts[0].function_response == None:
                raise Exception("Function response is None")
            
            if function_call_result.parts[0].function_response.response == None:
                raise Exception("Actual Result form fuction all is None")
            if args.verbose == True:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            
            function_call_result.role = "tool" 
            messages.append(function_call_result)

        if response.usage_metadata == None:
            raise RuntimeError("API Error")

    


if __name__ == "__main__":
    main()
