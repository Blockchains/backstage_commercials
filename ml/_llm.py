"""Shared OpenAI-compatible LLM client.

Provider priority (first configured key wins, override with LLM_PROVIDER):
  1. XAI_API_KEY         -> https://api.x.ai/v1            (default model grok-4.3)
  2. GEMINI_API_KEY      -> Google Gemini OpenAI endpoint  (default gemini-2.5-flash)
  3. OPENROUTER_API_KEY  -> https://openrouter.ai/api/v1   (default google/gemini-2.5-flash)

  4. NOVA_API_KEY        -> Amazon Nova OpenAI-compatible endpoint (default nova-2-lite-v1)

Importing this module never fails when no key is set; calls raise a clear error instead,
so the server can start and CI can import everything without secrets.
"""
import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

PROVIDERS = {
    "xai": ("XAI_API_KEY", "https://api.x.ai/v1", "grok-4.3", "XAI_MODEL"),
    "gemini": ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai/", "gemini-2.5-flash", "GEMINI_MODEL"),
    "openrouter": ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1", "google/gemini-2.5-flash", "OPENROUTER_MODEL"),
    "nova": ("NOVA_API_KEY", os.getenv("NOVA_BASE_URL", "https://api.nova.amazon.com/v1"), "nova-2-lite-v1", "NOVA_MODEL"),
}


def pick_provider():
    forced = os.getenv("LLM_PROVIDER", "").strip().lower()
    order = [forced] if forced in PROVIDERS else list(PROVIDERS)
    for name in order:
        key_env, base_url, default_model, model_env = PROVIDERS[name]
        key = os.getenv(key_env)
        if key:
            return name, key, base_url, os.getenv(model_env) or os.getenv("LLM_MODEL") or default_model
    return None, None, None, None


PROVIDER, _key, _base_url, MODEL = pick_provider()
client = OpenAI(api_key=_key, base_url=_base_url, timeout=120) if PROVIDER else None


def require_client():
    if client is None:
        raise RuntimeError(
            "No LLM API key configured. Set XAI_API_KEY, GEMINI_API_KEY or OPENROUTER_API_KEY in .env"
        )
    return client


def llm_available() -> bool:
    return client is not None
