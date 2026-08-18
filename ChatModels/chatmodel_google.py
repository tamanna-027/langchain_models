from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
#make a .env file and add your OPENAI_API_KEY=your_api_key_here

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-1.5-pro')

result = model.invoke('What is the capital of India')

print(result.content)