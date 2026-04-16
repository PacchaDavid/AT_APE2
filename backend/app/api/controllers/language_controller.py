from fastapi import APIRouter, Depends

from app.schemas.language_schemas import (
    AlphabetRequest,
    BinaryLanguageRequest,
    KleeneRequest,
    MembershipRequest,
)
from app.services.language_service import LanguageService

router = APIRouter(tags=["Language Operations"])


def get_language_service() -> LanguageService:
    """Dependency factory to keep controller independent from concrete wiring."""
    return LanguageService()


@router.post("/generate")
def generate(
    req: AlphabetRequest,
    service: LanguageService = Depends(get_language_service),
):
    return {"result": service.generate_chains(req.alphabet, req.max_len)}


@router.post("/membership")
def membership(
    req: MembershipRequest,
    service: LanguageService = Depends(get_language_service),
):
    return {"is_member": service.check_membership(req.chain, req.language)}


@router.post("/union")
def union(
    req: BinaryLanguageRequest,
    service: LanguageService = Depends(get_language_service),
):
    return {"result": service.union(req.l1, req.l2)}


@router.post("/concatenate")
def concatenate(
    req: BinaryLanguageRequest,
    service: LanguageService = Depends(get_language_service),
):
    return {"result": service.concatenate(req.l1, req.l2)}


@router.post("/kleene-star")
def kleene_star(
    req: KleeneRequest,
    service: LanguageService = Depends(get_language_service),
):
    result = service.kleene_star(req.language, req.max_iter)
    return {"result": result, "count": len(result)}


@router.post("/kleene-plus")
def kleene_plus(
    req: KleeneRequest,
    service: LanguageService = Depends(get_language_service),
):
    result = service.kleene_plus(req.language, req.max_iter)
    return {"result": result, "count": len(result)}
