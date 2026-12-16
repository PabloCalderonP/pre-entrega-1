from typing import Literal
from pydantic import BaseModel, Field


# Estructura de los mensajes del chat
class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


# Parámetros de configuración del modelo
class GenerationParams(BaseModel):
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int = Field(default=300, gt=0)


# Estructura de respuesta común
class ModelResponse(BaseModel):
    provider: str
    content: str