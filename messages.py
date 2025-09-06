from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Initialize model
model = ChatMistralAI(model="mistral-medium")

# Conversation
messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content="Tell me about langchain")
]

# Get response
result = model.invoke(messages)

# Add AI reply to history
messages.append(AIMessage(content=result.content))

# Print conversation in readable format
for msg in messages:
    print(f"{msg.type}: {msg.content}")
