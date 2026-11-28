import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv() 


api_key = os.getenv('api_key')
client = Groq(api_key=api_key)

while True:
    user_input = input("Enter a message: ")
    if user_input == "exit":
        print("Bye")
        break
    
    
    responses = client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content": user_input
            }
        ],
        model="openai/gpt-oss-120b"
    )
    
    result = responses.choices[0].message.content
    
    
    print(result)