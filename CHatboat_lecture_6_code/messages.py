from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()
llm=ChatOpenAI(model='gpt-4.1')

messages=[
    SystemMessage(content="You are a helpfull assistant"),
    HumanMessage(content="tell me about yourself")
]

result=llm.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)