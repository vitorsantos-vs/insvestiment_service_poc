import logging
from datetime import date

from sqlalchemy.orm import Session

from app.models.provento import Provento
from app.repositories.custodia_repo import CustodiaRepository
from app.schemas.provento import ProventoCreate, ProventoUpdate

logger = logging.getLogger(__name__)


class ProventosService:
    def __init__(self, db: Session) -> None:
        self.repo = CustodiaRepository(db)

    def listar_proventos(
        self,
        cliente_id: int,
        ticker: str | None = None,
        data_inicio: date | None = None,
        data_fim: date | None = None,
    ) -> list[Provento]:
        return self.repo.get_by_cliente(
            cliente_id, ticker=ticker, data_inicio=data_inicio, data_fim=data_fim,
        )

    def calcular_total(self, proventos: list[Provento]) -> float:
        return round(sum(p.total_receber for p in proventos), 2)

    def obter_provento(self, provento_id: int) -> Provento | None:
        return self.repo.get_by_id(provento_id)

    def criar_provento(self, dados: ProventoCreate) -> Provento:
        provento = Provento(
            cliente_id=dados.cliente_id,
            ticker=dados.ticker,
            quantidade=dados.quantidade,
            div_por_acao=dados.div_por_acao,
            data_pagamento=dados.data_pagamento,
        )
        return self.repo.create(provento)

    def atualizar_provento(
        self, provento: Provento, dados: ProventoUpdate,
    ) -> Provento:
        update_data = dados.model_dump(exclude_unset=True)
        if not update_data:
            return provento
        return self.repo.update(provento, update_data)

    def deletar_provento(self, provento: Provento) -> None:
        self.repo.delete(provento)

    def listar_tickers(self, cliente_id: int) -> list[str]:
        return self.repo.get_tickers_by_cliente(cliente_id)