from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    app_name:str="Enterprise Financial Intelligence Platform"
    app_version:str="1.0.0"

    #postgres settings
    postgres_db:str
    postgres_user:str
    postgres_password:str
    postgres_host:str="127.0.0.1"
    postgres_port:int=5433

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

settings = Settings()