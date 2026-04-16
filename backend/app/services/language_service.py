from typing import List


class LanguageService:
    """Contains business rules for operations over formal languages."""

    def generate_chains(self, alphabet: List[str], max_len: int) -> List[str]:
        # Build levels incrementally to generate all strings from length 0..max_len.
        result = [""]
        current_level = [""]

        for _ in range(max_len):
            next_level = []
            for chain in current_level:
                for symbol in alphabet:
                    next_level.append(chain + symbol)
            result.extend(next_level)
            current_level = next_level

        # Remove duplicates while preserving insertion order.
        return list(dict.fromkeys(result))

    def check_membership(self, chain: str, language: List[str]) -> bool:
        return chain in language

    def union(self, l1: List[str], l2: List[str]) -> List[str]:
        return list(set(l1) | set(l2))

    def concatenate(self, l1: List[str], l2: List[str]) -> List[str]:
        return [x + y for x in l1 for y in l2]

    def kleene_star(self, language: List[str], max_iter: int) -> List[str]:
        # Iterative closure: each round concatenates previous round with L.
        result = {""}
        current = {""}

        for _ in range(max_iter):
            new_chains = set()
            for chain in current:
                for symbol in language:
                    new_chains.add(chain + symbol)
            result.update(new_chains)
            current = new_chains

        return sorted(result, key=len)

    def kleene_plus(self, language: List[str], max_iter: int) -> List[str]:
        star = self.kleene_star(language, max_iter)
        return [item for item in star if item != ""]
