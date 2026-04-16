from typing import Dict, List

from infrastructure.http_client import ApiClient


class LanguageUseCases:
    """Capa de aplicacion: traduce acciones de UI a llamados de infraestructura."""

    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client

    def generate_strings(self, alphabet: List[str], max_len: int) -> Dict[str, object]:
        return self.api_client.post(
            "generate",
            {"alphabet": alphabet, "max_len": max_len},
        )

    def membership(self, chain: str, language: List[str]) -> Dict[str, object]:
        return self.api_client.post(
            "membership",
            {"chain": chain, "language": language},
        )

    def union(self, l1: List[str], l2: List[str]) -> Dict[str, object]:
        return self.api_client.post("union", {"l1": l1, "l2": l2})

    def concatenate(self, l1: List[str], l2: List[str]) -> Dict[str, object]:
        return self.api_client.post("concatenate", {"l1": l1, "l2": l2})

    def kleene_star(self, language: List[str], max_iter: int) -> Dict[str, object]:
        return self.api_client.post(
            "kleene-star",
            {"language": language, "max_iter": max_iter},
        )

    def kleene_plus(self, language: List[str], max_iter: int) -> Dict[str, object]:
        return self.api_client.post(
            "kleene-plus",
            {"language": language, "max_iter": max_iter},
        )
