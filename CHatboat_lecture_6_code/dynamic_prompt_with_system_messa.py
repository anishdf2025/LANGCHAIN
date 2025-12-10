from langchain_core.prompts import ChatPromptTemplate
chat_template=ChatPromptTemplate([
    ('system','you are helpfull {domain} expert'),
    ('human','Explain the simple terms ,what is {topic}')
])

prompt=chat_template.invoke({'domain':'cricket','topic':'ODI'})
print(prompt)