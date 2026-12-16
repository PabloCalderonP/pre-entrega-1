from typing import AsyncIterator

from anthropic import AsyncAnthropic

from base import BaseLLMClient
from config import settings
from schemas import ChatMessage, GenerationParams, ModelResponse


# Separar las instrucciones del sistema del resto de mensajes
def separar_system(messages: list[ChatMessage]):

    system = []
    resto = []

    for mensaje in messages:

        if mensaje.role == "system":
            system.append(mensaje.content)

        else:
            resto.append({
                "role": mensaje.role,
                "content": mensaje.content
            })

    return "\n".join(system), resto


class AnthropicClient(BaseLLMClient):

    # Constructor
    def __init__(self):

        if not settings.anthropic_api_key:
            raise ValueError("Falta ANTHROPIC_API_KEY en el archivo .env")

        self.client = AsyncAnthropic(
            api_key=settings.anthropic_api_key.get_secret_value(),
            max_retries=0
        )

    # Generar una respuesta completa
    async def generate(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> ModelResponse:

        system, resto = separar_system(messages)

        resp = await self.client.messages.create(
            model=settings.anthropic_model,
            system=system,
            messages=resto,
            max_tokens=params.max_tokens
        )

        return ModelResponse(
            provider="anthropic",
            content="".join(
                bloque.text
                for bloque in resp.content
                if bloque.type == "text"
            )
        )

    # Generar una respuesta progresiva
    async def stream(
        self,
        messages: list[ChatMessage],
        params: GenerationParams
    ) -> AsyncIterator[str]:

        system, resto = separar_system(messages)

        async with self.client.messages.stream(
            model=settings.anthropic_model,
            system=system,
            messages=resto,
            max_tokens=params.max_tokens
        ) as respuesta:

            async for pedazo in respuesta.text_stream:
                yield pedazo