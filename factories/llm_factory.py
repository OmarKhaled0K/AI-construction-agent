from abc import ABC, abstractmethod
import openai
import anthropic
from config.settings import settings

class BaseLLM(ABC):
    @abstractmethod
    async def generate(self, prompt: str) -> str:
        pass
    
    @abstractmethod
    async def generate_sql(self, description: str) -> str:
        pass
    
    @abstractmethod
    async def explain_pricing(self, analysis: dict) -> str:
        pass

class OpenAILLM(BaseLLM):
    def __init__(self, model_name: str):
        self.model_name = model_name
        openai.api_key = settings.OPENAI_API_KEY
    
    async def generate(self, prompt: str) -> str:
        response = await openai.ChatCompletion.acreate(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    
    async def generate_sql(self, description: str) -> str:
        prompt = f"Generate a SQL query for: {description}"
        return await self.generate(prompt)
    
    async def explain_pricing(self, analysis: dict) -> str:
        prompt = f"Explain this pricing analysis in natural language: {analysis}"
        return await self.generate(prompt)

class AnthropicLLM(BaseLLM):
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.client = anthropic.Client(api_key=settings.ANTHROPIC_API_KEY)
    
    async def generate(self, prompt: str) -> str:
        response = await self.client.messages.create(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content
    
    async def generate_sql(self, description: str) -> str:
        prompt = f"Generate a SQL query for: {description}"
        return await self.generate(prompt)
    
    async def explain_pricing(self, analysis: dict) -> str:
        prompt = f"Explain this pricing analysis in natural language: {analysis}"
        return await self.generate(prompt)