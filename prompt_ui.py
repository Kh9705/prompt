# this is static prompt

# from langchain_mistralai import ChatMistralAI
# from dotenv import load_dotenv
# import streamlit as st #webd in python

# load_dotenv()
# model=ChatMistralAI(model="mistral-medium")

# st.header('Research tool')

# user_input= st.text_input("Enter youtr prompt")

# if st.button('Summarize'):
#     result= model.invoke(user_input) #static prompt depends on user most npow we will make dynamic prompt
#     st.write(result.content)

#Dynamic prompt

from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import load_prompt

# 1) Load environment variables (expects MISTRAL_API_KEY in .env)
load_dotenv()

# 2) Initialize Mistral model
model = ChatMistralAI(model="mistral-medium")

# 3) Streamlit UI
st.header("Research Tool")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"]
)

length_input = st.selectbox(
    "Select Explanation Length",
    ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"]
)

# 4) Load prompt schema file 
template = load_prompt("template.json")

# 5) Run chain on click
if st.button("Generate explanation"):
    chain = template | model
    result = chain.invoke({
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input
    })
    st.markdown(result.content)  # markdown renders nicer than st.write
