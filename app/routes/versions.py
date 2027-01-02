from fastapi import APIRouter

from app.models.responses import VersionSummary
from app.services import loader

router = APIRouter()


@router.get(
    "/versions",
    response_model=list[VersionSummary],
    summary="Lista as versões do Anexo VIII",
    description="Mostra as versões carregadas e quantos subitens cada uma tem.",
)
def list_versions():
    return [
        {"version": version, "total_itens": loader.count_items(version)}
        for version in loader.get_versions()
    ]
