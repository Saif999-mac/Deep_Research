import os
from agents import ModelSettings, OpenAIChatCompletionsModel, set_tracing_disabled
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

# OpenRouter configuration
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Default models - using free models on OpenRouter
# NVIDIA Nemotron 3 Ultra: nvidia/nemotron-3-ultra
# Other free options: google/gemma-2-9b-it:free, meta-llama/llama-3.1-8b-instruct:free, etc.
DEFAULT_MODEL = os.getenv("OPENROUTER_MODEL", "nvidia/nemotron-3-ultra-550b-a55b:free")
PLANNER_MODEL = os.getenv("OPENROUTER_PLANNER_MODEL", DEFAULT_MODEL)
SEARCH_MODEL = os.getenv("OPENROUTER_SEARCH_MODEL", DEFAULT_MODEL)
WRITER_MODEL = os.getenv("OPENROUTER_WRITER_MODEL", DEFAULT_MODEL)
EMAIL_MODEL = os.getenv("OPENROUTER_EMAIL_MODEL", DEFAULT_MODEL)

# Number of searches to plan
HOW_MANY_SEARCHES = int(os.getenv("HOW_MANY_SEARCHES", 5))


def _build_default_headers() -> dict[str, str] | None:
    """Build default headers for OpenRouter (optional but recommended)."""
    headers: dict[str, str] = {}
    if referer := os.getenv("OPENROUTER_HTTP_REFERER"):
        headers["HTTP-Referer"] = referer
    headers["X-Title"] = os.getenv("OPENROUTER_X_TITLE", "Deep Research Agent")
    return headers or None


def _require_openrouter_api_key() -> str:
    """Get OpenRouter API key or raise error."""
    api_key = OPENROUTER_API_KEY
    if not api_key:
        raise RuntimeError(
            "OPENROUTER_API_KEY is required to run this project with OpenRouter. "
            "Get a free key from https://openrouter.ai/keys"
        )
    return api_key


# Enable tracing by default (set ENABLE_AGENT_TRACING=false to disable)
# Traces require OPENAI_API_KEY to appear in platform.openai.com
if os.getenv("ENABLE_AGENT_TRACING", "true").lower() in {"0", "false", "no"}:
    set_tracing_disabled(True)
else:
    # Ensure tracing is enabled
    pass  # tracing is enabled by default in the SDK

# Create OpenRouter client
openrouter_client = AsyncOpenAI(
    base_url=OPENROUTER_BASE_URL,
    api_key=_require_openrouter_api_key(),
    default_headers=_build_default_headers(),
)

# Create model instances for different agents
planner_model = OpenAIChatCompletionsModel(
    model=PLANNER_MODEL,
    openai_client=openrouter_client,
)

search_model = OpenAIChatCompletionsModel(
    model=SEARCH_MODEL,
    openai_client=openrouter_client,
)

writer_model = OpenAIChatCompletionsModel(
    model=WRITER_MODEL,
    openai_client=openrouter_client,
)

email_model = OpenAIChatCompletionsModel(
    model=EMAIL_MODEL,
    openai_client=openrouter_client,
)

# Default model (for backward compatibility)
default_model = OpenAIChatCompletionsModel(
    model=DEFAULT_MODEL,
    openai_client=openrouter_client,
)

# Model settings for different use cases
search_model_settings = ModelSettings(
    tool_choice="required",
    temperature=0.1,
    parallel_tool_calls=True,
)

writer_model_settings = ModelSettings(
    temperature=0.2,
    max_tokens=12000,
)

planner_model_settings = ModelSettings(
    temperature=0.2,
)

email_model_settings = ModelSettings(
    tool_choice="required",
    temperature=0.1,
)