import os

from dotenv import load_dotenv
from langchain_core.caches import InMemoryCache
from langchain_openai import ChatOpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment."
    )

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL", "gpt-5-mini"),
    temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.2")),
    api_key=api_key,
    cache=InMemoryCache(),
)
