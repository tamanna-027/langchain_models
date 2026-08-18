from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
#make a .env file and add your OPENAI_API_KEY=your_api_key_here

load_dotenv()

model = ChatAnthropic(model='claude-3-5-sonnet-20241022')

result = model.invoke('What is the capital of India')

print(result.content)