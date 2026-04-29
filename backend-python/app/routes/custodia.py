import logging
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.provento import (
    MessageResponse,
    ProventoCreate,
    ProventoListResponse,
    ProventoResponse,
    ProventoUpdate,
)
from app.services.proventos_service import ProventosService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/custodia", tags=["Custodia"])


def _get_service(db: Session = Depends(get_db)) -> ProventosService:
    return ProventosService(db)


@router.get(
    "/{cliente_id}",
    response_model=ProventoListResponse,
    summary="Busca a posicao consolidada de proventos de um cliente",
    description="Retorna todos os proventos em custodia de um cliente, "
    "com filtros opcionais por ticker e intervalo de datas.",
)
def get_custodia(
    cliente_id: int,
    ticker: str | None = Query(None, description="Filtrar por ticker (ex: PETR4)"),
    data_inicio: date | None = Query(None, description="Data inicial (YYYY-MM-DD)"),
    data_fim: date | None = Query(None, description="Data final (YYYY-MM-DD)"),
    service: ProventosService = Depends(_get_service),
) -> ProventoListResponse:
    proventos = service.listar_proventos(
        cliente_id, ticker=ticker, data_inicio=data_inicio, data_fim=data_fim,
    )
    total = service.calcular_total(proventos)

    dados = [
        ProventoResponse(
            id=p.id,
            cliente_id=p.cliente_id,
            ticker=p.ticker,
            quantidade=p.quantidade,
            div_por_acao=p.div_por_acao,
            data_pagamento=p.data_pagamento,
            total_receber=p.total_receber,
        )
        for p in proventos
    ]

    return ProventoListResponse(
        status="sucesso",
        total_proventos=total,
        quantidade_ativos=len(dados),
        dados=dados,
    )


@router.get(
    "/{cliente_id}/tickers",
    response_model=list[str],
    summary="Lista os tickers em custodia de um cliente",
)
def get_tickers(
    cliente_id: int,
    service: ProventosService = Depends(_get_service),
) -> list[str]:
    return service.listar_tickers(cliente_id)


@router.post(
    "/",
    response_model=ProventoResponse,
    status_code=201,
    summary="Cadastra um novo provento em custodia",
)
def create_provento(
    dados: ProventoCreate,
    service: ProventosService = Depends(_get_service),
) -> ProventoResponse:
    provento = service.criar_provento(dados)
    return ProventoResponse(
        id=provento.id,
        cliente_id=provento.cliente_id,
        ticker=provento.ticker,
        quantidade=provento.quantidade,
        div_por_acao=provento.div_por_acao,
        data_pagamento=provento.data_pagamento,
        total_receber=provento.total_receber,
    )


@router.patch(
    "/{provento_id}",
    response_model=ProventoResponse,
    summary="Atualiza parcialmente um provento existente",
)
def update_provento(
    provento_id: int,
    dados: ProventoUpdate,
    service: ProventosService = Depends(_get_service),
) -> ProventoResponse:
    provento = service.obter_provento(provento_id)
    if not provento:
        raise HTTPException(status_code=404, detail="Provento nao encontrado")

    provento = service.atualizar_provento(provento, dados)
    return ProventoResponse(
        id=provento.id,
        cliente_id=provento.cliente_id,
        ticker=provento.ticker,
        quantidade=provento.quantidade,
        div_por_acao=provento.div_por_acao,
        data_pagamento=provento.data_pagamento,
        total_receber=provento.total_receber,
    )


@router.delete(
    "/{provento_id}",
    response_model=MessageResponse,
    summary="Remove um provento",
)
def delete_provento(
    provento_id: int,
    service: ProventosService = Depends(_get_service),
) -> MessageResponse:
    provento = service.obter_provento(provento_id)
    if not provento:
        raise HTTPException(status_code=404, detail="Provento nao encontrado")

    service.deletar_provento(provento)
    return MessageResponse(status="sucesso", mensagem="Provento removido com sucesso")