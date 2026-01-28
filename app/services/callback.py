from typing import Dict
import time
import httpx
from app.core.config import settings


def send_callback(payload: Dict) -> None:
    if not settings.callback_enabled:
        return

    headers = {"Content-Type": "application/json"}
    last_error: str | None = None

    for attempt in range(1, settings.callback_max_retries + 1):
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.post(settings.callback_url, json=payload, headers=headers)
                if 200 <= response.status_code < 300:
                    return
                last_error = f"HTTP {response.status_code}"
        except httpx.HTTPError as exc:
            last_error = str(exc)

        if attempt < settings.callback_max_retries:
            time.sleep(settings.callback_retry_delay_seconds)

    if last_error:
        print(f"Callback failed after {settings.callback_max_retries} attempts: {last_error}")
