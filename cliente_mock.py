import asyncio
from typing import AsyncIterator

from base import BaseLLMClient
from schemas import ChatMessage, GenerationParams, ModelResponse


# Respuesta simulada de la inteligencia artificial
RESPUESTA = (
    "La entropía es una magnitud física relacionada con el número "
    "de configuraciones microscópicas posibles de un sistema. "
    "Por ejemplo, cuando un gas se expande libremente en un "
    "recipiente aislado, su entropía aumenta."
)


class MockClient(BaseLLMClient):

    # Generar una respuesta completa
    async def generate(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> ModelResponse:

        # Simular el tiempo de espera de una API
        await asyncio.sleep(0.5)

        return ModelResponse(
            provider="mock",
            content=RESPUESTA
        )

    # Generar una respuesta palabra por palabra
    async def stream(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> AsyncIterator[str]:

        for palabra in RESPUESTA.split():
            await asyncio.sleep(0.1)
            yield palabra + " "