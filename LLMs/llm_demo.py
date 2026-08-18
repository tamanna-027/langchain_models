from langchain_openai import OpenAI
from dotenv import load_dotenv
#make a .env file and add your OPENAI_API_KEY=your_api_key_here

load_dotenv()

llm = OpenAI(model='gpt-3.5-turbo-instruct')

result = llm.invoke("What is the capital of India")

print(result)