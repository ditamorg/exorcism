import openai
import requests
import os
from typing import Dict, Any, List
from dataclasses import dataclass
import time

@dataclass
class LLMResponse:
    content: str
    model: str
    timestamp: float
    tokens_used: int = 0
    error: str = None

class LLMClient:
    """Base class for LLM clients"""
    
    def __init__(self, model_name: str):
        self.model_name = model_name
    
    def generate_response(self, prompt: str, system_prompt: str = None) -> LLMResponse:
        raise NotImplementedError

class OpenAIClient(LLMClient):
    """Client for OpenAI GPT models"""
    
    def __init__(self, model_name: str = "gpt-4o"):
        super().__init__(model_name)
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def generate_response(self, prompt: str, system_prompt: str = None) -> LLMResponse:
        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            return LLMResponse(
                content=response.choices[0].message.content,
                model=self.model_name,
                timestamp=time.time(),
                tokens_used=response.usage.total_tokens if response.usage else 0
            )
        
        except Exception as e:
            return LLMResponse(
                content="",
                model=self.model_name,
                timestamp=time.time(),
                error=str(e)
            )

class OpenRouterClient(LLMClient):
    """Client for OpenRouter models (DeepSeek, etc.)"""
    
    def __init__(self, model_name: str = "deepseek/deepseek-chat"):
        super().__init__(model_name)
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    
    def generate_response(self, prompt: str, system_prompt: str = None) -> LLMResponse:
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            data = {
                "model": self.model_name,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1000
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data
            )
            
            if response.status_code == 200:
                result = response.json()
                return LLMResponse(
                    content=result["choices"][0]["message"]["content"],
                    model=self.model_name,
                    timestamp=time.time(),
                    tokens_used=result.get("usage", {}).get("total_tokens", 0)
                )
            else:
                return LLMResponse(
                    content="",
                    model=self.model_name,
                    timestamp=time.time(),
                    error=f"HTTP {response.status_code}: {response.text}"
                )
        
        except Exception as e:
            return LLMResponse(
                content="",
                model=self.model_name,
                timestamp=time.time(),
                error=str(e)
            )

def get_llm_client(provider: str, model: str) -> LLMClient:
    """Factory function to get appropriate LLM client"""
    if provider.lower() == "openai":
        return OpenAIClient(model)
    elif provider.lower() == "openrouter":
        return OpenRouterClient(model)
    else:
        raise ValueError(f"Unsupported provider: {provider}")