from langchain.agents import create_agent

def create_agent_executor(model, tools):
    return create_agent(model, tools)

