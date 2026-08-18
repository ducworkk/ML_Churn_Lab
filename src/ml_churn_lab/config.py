from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_name: str = "ML_Churn_Lab"
    env: str = os.getenv("APP_ENV", "production")
    batch_size: int = 125
    timeout_sec: float = 12.5
