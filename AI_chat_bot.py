from groq import Groq
import os
from dotenv import load_dotenv
import json


load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

name=input("what call I call you?")
l=[]

messages=[{'role':'system',
           'content':f"You are a helpful chatbot talking to {name}. Reply in 1-2 lines and always ask a relevant follow-up question."}]
print("To Quit Type 'Exit'")
while True:
   
    chat=input("YOU:")
    if chat.lower()=='exit':
        break
    messages.append({'role':'user','content':chat})

    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages)
    result=response.choices[0].message.content
    l.append([{'role':'assistant','content':result}])
    print()
    print('BOT:',result)
    print()
    
    json.dumps(messages, indent=2)
