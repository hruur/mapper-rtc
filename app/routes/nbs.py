from fastapi import APIRouter

from app.errors import check_version, invalid_code, not_found
from app.models.responses import NbsResponse
from app.services import loader
from app.services.codes import normalize_nbs_code

router = APIRouter()


@router.get(
    "/{version}/nbs/{code}",
    response_model=NbsResponse,
    summary="Consulta uma NBS",
    description="Retorna os subitens da LC 116 em que a NBS aparece. Formatos aceitos: 1.0105.70.00 ou 101057000.",
    responses={"4XX": {"description": "400: código inválido. 404: versão ou código não encontrado."}},
)
def get_nbs(version: str, code: str):
    check_version(version)

    nbs_code = normalize_nbs_code(code)
    if nbs_code is None:
        raise invalid_code("NBS", code, "X.XXXX.XX.XX", "1.0105.70.00")

    result = loader.get_by_nbs(version, nbs_code)
    if result is None:
        raise not_found("NBS", nbs_code, version)

    return result
