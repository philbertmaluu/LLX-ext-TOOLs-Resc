from src.config import setup
from src.models import create_model
from src.tools import calculator
from src.agents import create_agent_executor
from src.ui import show_welcome
from src.app.conversation import start_conversation

def run():
    setup()
    agent = create_agent_executor(create_model(), [calculator])
    show_welcome()
    start_conversation(agent)

