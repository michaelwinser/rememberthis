from rememberthis.llm import LLMResult, ask, build_system_prompt


class TestBuildSystemPrompt:
    def test_includes_log_content(self) -> None:
        prompt = build_system_prompt("2025-01-01 drill in garage")
        assert "drill in garage" in prompt

    def test_empty_log_placeholder(self) -> None:
        prompt = build_system_prompt("")
        assert "empty" in prompt.lower()

    def test_contains_markers(self) -> None:
        prompt = build_system_prompt("some content")
        assert "BEGIN LOG" in prompt
        assert "END LOG" in prompt


class TestAsk:
    def test_returns_llm_result(self, mock_ollama, mock_settings) -> None:
        result = ask("where is my drill?", "", mock_settings)
        assert isinstance(result, LLMResult)
        assert "garage" in result.response.lower()

    def test_strips_response(self, mock_ollama, mock_settings) -> None:
        result = ask("where is my drill?", "", mock_settings)
        assert result.response == result.response.strip()
