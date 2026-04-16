from typing import Any, Dict

import requests


class ApiClientError(Exception):
    """Error controlado para fallas de red o respuestas invalidas del backend."""


class ApiClient:
    def __init__(self, base_url: str, timeout: int = 20) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def post(self, endpoint: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        try:
            response = requests.post(url, json=payload, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            raise ApiClientError(f"No se pudo conectar con {url}: {exc}") from exc
        except ValueError as exc:
            raise ApiClientError("El backend devolvio una respuesta no JSON") from exc
