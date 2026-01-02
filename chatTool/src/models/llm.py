from langchain_openai import ChatOpenAI

def create_model(temperature=0):
    return ChatOpenAI(temperature=temperature)

