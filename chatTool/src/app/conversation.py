from src.handlers import stream_response, handle_api_error
from src.ui import show_goodbye

def start_conversation(agent):
    while True:
        user_input = input("\nYou: ").strip().lower()
        if user_input == "exit":
            show_goodbye()
            break
        print("\n Assistant: ", end="", flush=True)
        handle_api_error(stream_response, agent, user_input)
        print()

