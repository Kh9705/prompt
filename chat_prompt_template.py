from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage,SystemMessage

chat_template=ChatPromptTemplate([
    ('system',"You are a helpful {domain} expert"),
    ('human',"Explain in simple terms what is {topic}")
    #Does not work not everything correct in langchain new library
   # SystemMessage(content="You are a helpful {domain} expert"),
    #HumanMessage(content="Explain in simple terms what is {topic}")
]
)

prompt= chat_template.invoke({'domain':'cricket', 'topic':'Dusra'})

print(prompt)