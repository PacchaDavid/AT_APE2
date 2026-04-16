from typing import List

from pydantic import BaseModel, Field


class AlphabetRequest(BaseModel):
    alphabet: List[str] = Field(..., description="Alphabet symbols, e.g. ['a', 'b']")
    max_len: int = Field(..., ge=0, description="Maximum generated string length")


class MembershipRequest(BaseModel):
    chain: str = Field(..., description="String to validate")
    language: List[str] = Field(..., description="Target language")


class BinaryLanguageRequest(BaseModel):
    l1: List[str] = Field(..., description="First language")
    l2: List[str] = Field(..., description="Second language")


class KleeneRequest(BaseModel):
    language: List[str] = Field(..., description="Input language")
    max_iter: int = Field(..., ge=0, description="Maximum concatenation depth")
