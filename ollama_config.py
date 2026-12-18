import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import (
    set_default_openai_api,
    set_default_openai_client,
    set_tracing_export_api_key,
)


def init_ollama_with_tracing() -> None:
    """Load .env, route LLM calls to local Ollama, and send traces to OpenAI."""
    load_dotenv()

    # 1. Route model inference to local Ollama (do not use this client for tracing)
    ollama_client = AsyncOpenAI(
        base_url=os.getenv("OPENAI_BASE_URL", "http://localhost:11434/v1"),
        api_key="ollama",
    )
    set_default_openai_client(ollama_client, use_for_tracing=False)

    # 2. Force Chat Completions API (required for Ollama)
    set_default_openai_api("chat_completions")

    # 3. Export traces to OpenAI's dashboard using your real OPENAI_API_KEY
    set_tracing_export_api_key(os.environ["OPENAI_API_KEY"])
