import asyncio
import openai
import anthropic

from base import BaseLLMClient
from config import settings
from cliente_openai import OpenAIClient
from cliente_anthropic import AnthropicClient
from cliente_mock import MockClient
from schemas import ChatMessage, GenerationParams, ModelResponse


# Errores temporales que permiten reintentos
ERRORES_TEMPORALES = (
    TimeoutError,
    openai.RateLimitError,
    openai.APIConnectionError,
    openai.InternalServerError,
    anthropic.RateLimitError,
    anthropic.APIConnectionError,
    anthropic.InternalServerError,
)


# Errores de autenticación
ERRORES_AUTENTICACION = (
    openai.AuthenticationError,
    anthropic.AuthenticationError,
)


# Errores generales de los proveedores
ERRORES_PROVEEDOR = (
    openai.APIError,
    anthropic.APIError,
)


# Fábrica de clientes
def crear_cliente() -> BaseLLMClient:

    proveedor = settings.llm_provider

    if proveedor == "openai":

        if not settings.openai_api_key:
            raise ValueError("Falta OPENAI_API_KEY en el .env")

        return OpenAIClient()

    if proveedor == "anthropic":

        if not settings.anthropic_api_key:
            raise ValueError("Falta ANTHROPIC_API_KEY en el .env")

        return AnthropicClient()

    if proveedor == "mock":
        return MockClient()

    raise ValueError(f"Proveedor desconocido: {proveedor}")


# Generar respuestas con reintentos
async def generar_con_reintentos(
    cliente: BaseLLMClient,
    messages: list[ChatMessage],
    params: GenerationParams,
    intentos: int = 3
) -> ModelResponse | None:

    for intento in range(1, intentos + 1):

        try:
            # Tiempo máximo de espera por intento
            async with asyncio.timeout(30):

                return await cliente.generate(
                    messages,
                    params
                )

        except ERRORES_AUTENTICACION:

            print("❌ Error de autenticación. Revisa tu clave API.")
            return None

        except ERRORES_TEMPORALES:

            print(
                f"⚠️ Error temporal. "
                f"Intento {intento} de {intentos}"
            )

            if intento < intentos:
                # Espera exponencial de 2 y 4 segundos
                await asyncio.sleep(2 ** intento)

        except ERRORES_PROVEEDOR as error:

            print(
                f"❌ Error del proveedor: "
                f"{type(error).__name__}"
            )

            return None

    print("❌ Se han agotado los intentos disponibles.")

    return None