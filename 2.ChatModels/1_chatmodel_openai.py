from langchain_openai import ChatOpenAi
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAi(model='gpt-4', temperatur=1.5, max_completion_tokens=10)

result = model.invoke("What is the capital of India?")

print(result.content)

