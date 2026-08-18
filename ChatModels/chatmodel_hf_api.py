from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
#make a .env file and add your OPENAI_API_KEY=your_api_key_here

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "",
    #in repo id mention model name from hugging face.
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm)

result = model.invoke("what is the captial of india?")

print(result.content)

