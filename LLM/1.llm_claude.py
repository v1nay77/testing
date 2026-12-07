from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

load_dotenv()

#model= ChatAnthropic(model="claude-sonnet-5", temperature=1, max_tokens=25)
#prompt=input("Enter your prompt: ")
#result= model.stream(prompt)

#print(result)

model= ChatAnthropic(model="claude-sonnet-5", max_tokens=100)
prompt=input("Enter your prompt: ")
for chunk in model.stream(prompt):
    print(chunk.text, end="", flush=True)
print()