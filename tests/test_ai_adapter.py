import pytest
from app.services.summary_service import SummaryService

@pytest.mark.asyncio
async def test_ai_service_mocked(monkeypatch):
    # Prepared a fake ollama.chat response structure
    fake_response = {"message": {"content": "mocked summary"}}

    # Monkeypatch the ollama.chat function used inside the service
    import ollama as _ollama

    def fake_chat(model, messages):
        return fake_response

    monkeypatch.setattr(_ollama, "chat", fake_chat)

    service = SummaryService()
    result = await service.generate_summary("Hello World")

    # New implementation returns the summary string
    assert isinstance(result, str)
    assert result == "mocked summary"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])