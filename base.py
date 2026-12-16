from abc import ABC, abstractmethod
from typing import AsyncIterator

from schemas import ChatMessage, GenerationParams, ModelResponse


class BaseLLMClient(ABC):

    # Generar una respuesta completa
    @abstractmethod
    async def generate(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> ModelResponse:
        ...

    # Generar una respuesta progresiva
    @abstractmethod
    def stream(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> AsyncIterator[str]:
        ...