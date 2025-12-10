from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
llm=ChatOpenAI(model='gpt-4.1')
messages=[
   SystemMessage(content="you are helpfull ai assistant") 
]
while True:
    user_input=input("you:")
    messages.append(HumanMessage(content=user_input))
    if user_input=='exit':
        break
    result=llm.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print("AI :",result.content)
print(messages)