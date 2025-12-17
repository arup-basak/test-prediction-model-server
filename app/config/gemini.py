import os

from dotenv import load_dotenv
from langchain_core.caches import InMemoryCache
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY environment variable is not set. "
        "Please set it in your .env file or environment."
    )

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3-flash-preview"),
    temperature=float(os.getenv("OPENAI_TEMPERATURE", "0.2")),
    api_key=api_key,
    cache=InMemoryCache(),
)
