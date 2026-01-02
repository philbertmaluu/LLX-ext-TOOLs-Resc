from langchain_core.messages import HumanMessage

def stream_response(agent_executor, user_input):
    for chunk in agent_executor.stream(
        {"messages": [HumanMessage(content=user_input)]}
    ):
        if isinstance(chunk, dict):
            for node_data in chunk.values():
                if isinstance(node_data, dict) and "messages" in node_data:
                    for message in node_data["messages"]:
                        if hasattr(message, 'content') and message.content:
                            print(message.content, end="", flush=True)

