from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
#make a .env file and add your OPENAI_API_KEY=your_api_key_here

load_dotenv()

model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)

#temperature value can be between 0 and 2. Higher the value, more creative the output will be. Lower the value, more deterministic the output will be.

#max_completion_tokens is the maximum number of tokens that can be generated in the output. You can set it according to your requirement.used while development when you have restricted tokens. In production, you can set it to a higher value.

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)
#chatmodels are output contain more than one message ...need to specify the message index to get the content of that message. In this case, we are getting the content of the first message.