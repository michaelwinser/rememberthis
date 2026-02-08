from dataclasses import dataclass

import ollama

from rememberthis.config import Settings

SYSTEM_PROMPT_TEMPLATE = """\
You are a personal item location tracker. The user tells you where they put things, \
and later asks where things are.

Below is the complete log of items the user has recorded, with timestamps. \
The most recent entry for an item is its current location.

--- BEGIN LOG ---
{log_content}
--- END LOG ---

Answer the user's question about where their items are based on the log above. \
Use the most recent log entry for each item. If the item is not in the log, say so clearly. \
Keep responses concise and helpful.
"""


@dataclass
class LLMResult:
    response: str
    raw: str


def build_system_prompt(log_content: str) -> str:
    return SYSTEM_PROMPT_TEMPLATE.format(log_content=log_content or "(empty — no items recorded yet)")


def ask(user_input: str, log_content: str, settings: Settings) -> LLMResult:
    """Send user input to Ollama and return the response."""
    client = ollama.Client(host=settings.ollama_host)
    system_prompt = build_system_prompt(log_content)

    resp = client.chat(
        model=settings.ollama_model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input},
        ],
    )

    raw = resp.message.content
    return LLMResult(response=raw.strip(), raw=raw)
