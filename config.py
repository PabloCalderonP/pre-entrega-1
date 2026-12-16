from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Leer las variables del archivo .env
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    # Proveedor de inteligencia artificial
    llm_provider: str = "mock"

    # Configuración de OpenAI
    openai_api_key: SecretStr | None = None
    openai_model: str = "gpt-6-luna"

    # Configuración de Anthropic
    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-haiku-5-5"


# Crear una instancia de configuración
settings = Settings()