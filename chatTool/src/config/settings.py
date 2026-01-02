import warnings
from dotenv import load_dotenv

warnings.filterwarnings("ignore", message=".*Pydantic V1.*")

def setup():
    load_dotenv()

