from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    api_key: str = "change_me"
    callback_enabled: bool = False
    callback_url: str = "https://hackathon.guvi.in/api/updateHoneyPotFinalResult"
    callback_max_retries: int = 3
    callback_retry_delay_seconds: float = 1.5
    session_enabled: bool = True
    session_ttl_seconds: int = 3600

    class Config:
        env_file = ".env"


settings = Settings()
