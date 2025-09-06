from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage

load_dotenv()

model = ChatMistralAI(model="mistral-medium")

chat_history=[
    SystemMessage(content="You are a helpful AI Assitant")
]
while True:
    user_input= input('You: ')
    chat_history.append(HumanMessage(content="user_input"))#added new for prev. responses
    if user_input=='exit':
        break
    result=model.invoke("Answer in 2-3 lines {chat_history}")
    #we can add answer in 2-3 lines to make it according to or need
    #also it does not store our chat history
    chat_history.append(AIMessage(content="result.content")) #message kisne bheja tha vo humein pata nahi hai
    #so we should also store who has sent the message
    print("AI: ",result.content)

print(chat_history)