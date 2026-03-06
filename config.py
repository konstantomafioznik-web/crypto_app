from pydantic_settings import BaseSettings, SettingsConfigDict
# переменные окружения

class Settings(BaseSettings):
    CMC_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()