from config import settings
from ollama import chat, ChatResponse
import asyncio
from typing import Optional
from pydantic import BaseModel, ValidationError


class SummaryOutput(BaseModel):
    summary: str
    word_count: int = None

class SummaryService:
    def __init__(self):
        self.default_model = settings.OLLAMA_MODEL
        self.token_limit = settings.TOKEN_LIMIT
        self.temperature = settings.TEMPERATURE
        self.top_p = settings.TOP_P

    async def generate_summary(self, text: str, model: Optional[str] = None) -> str:
        model_to_use = model or self.default_model

        content = f"Summarize the following text in a concise manner: {text}"

        # Calling ollama.chat with configured parameters
        response: ChatResponse = chat(
            model=model_to_use,
            messages=[{
                'role': 'user',
                'content': content,
            }],
            options={
                'num_predict': self.token_limit,
                'temperature': self.temperature,
                'top_p': self.top_p,
            }
        )
        
        if not response or not response.get('message'):
            return "No summary could be generated."
        
        summary_text = response['message'].get('content', '').strip()
        
        if not summary_text:
            return "No summary could be generated."
        
        try:
            output = SummaryOutput(
                summary=summary_text,
                word_count=len(summary_text.split())
            )
            return output.summary
        except ValidationError as e:
            return summary_text