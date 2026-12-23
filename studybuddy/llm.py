import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    """Return the chat model chosen by LLM_PROVIDER in .env (groq or ollama)."""
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        return ChatGroq(model="openai/gpt-oss-120b", temperature=temperature)
    if provider == "ollama":
        return ChatOllama(model="llama3.2", temperature=temperature)

    raise ValueError(f"LLM_PROVIDER must be 'groq' or 'ollama', not '{provider}'")