from pathlib import Path
from unittest.mock import MagicMock

import pytest

from rememberthis.config import Settings
from rememberthis.llm import LLMResult


@pytest.fixture
def tmp_log(tmp_path: Path) -> Path:
    return tmp_path / "test_items.log"


@pytest.fixture
def mock_settings(tmp_log: Path) -> Settings:
    return Settings(
        log_file_path=tmp_log,
        ollama_model="test-model",
        ollama_host="http://localhost:11434",
    )


@pytest.fixture
def mock_ollama(monkeypatch: pytest.MonkeyPatch) -> None:
    """Mock Ollama to return a plain text response."""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.message.content = "Your drill is in the garage."
    mock_client.return_value.chat.return_value = mock_response
    monkeypatch.setattr("rememberthis.llm.ollama.Client", mock_client)


@pytest.fixture
def mock_ask(monkeypatch: pytest.MonkeyPatch) -> None:
    """Mock the ask() function to return a response."""
    monkeypatch.setattr(
        "rememberthis.api.ask",
        lambda *_args, **_kwargs: LLMResult(
            response="Your drill is in the garage.",
            raw="Your drill is in the garage.",
        ),
    )
