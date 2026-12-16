from typing import AsyncIterator

from openai import AsyncOpenAI

from base import BaseLLMClient
from config import settings
from schemas import ChatMessage, GenerationParams, ModelResponse


# Construir los parámetros de generación de OpenAI
def construir_parametros(params: GenerationParams) -> dict:

    extra = {
        "max_completion_tokens": params.max_tokens
    }

    # Enviar temperature solamente cuando se especifique
    if params.temperature is not None:
        extra["temperature"] = params.temperature

    return extra


class OpenAIClient(BaseLLMClient):

    # Constructor
    def __init__(self):

        if not settings.openai_api_key:
            raise ValueError("Falta OPENAI_API_KEY en el archivo .env")

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key.get_secret_value(),
            max_retries=0
        )

    # Generar una respuesta completa
    async def generate(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> ModelResponse:

        resp = await self.client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                mensaje.model_dump()
                for mensaje in messages
            ],
            **construir_parametros(params)
        )

        return ModelResponse(
            provider="openai",
            content=resp.choices[0].message.content or ""
        )

    # Generar una respuesta progresiva
    async def stream(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> AsyncIterator[str]:

        respuesta = await self.client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                mensaje.model_dump()
                for mensaje in messages
            ],
            stream=True,
            **construir_parametros(params)
        )

        async for pedazo in respuesta:

            if pedazo.choices:
                texto = pedazo.choices[0].delta.content

                if texto:
                    yield texto