import logging
from datetime import date

from sqlalchemy.orm import Session

from app.models.provento import Provento

logger = logging.getLogger(__name__)


class CustodiaRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_cliente(
        self,
        cliente_id: int,
        ticker: str | None = None,
        data_inicio: date | None = None,
        data_fim: date | None = None,
    ) -> list[Provento]:
        query = self.db.query(Provento).filter(Provento.cliente_id == cliente_id)

        if ticker:
            query = query.filter(Provento.ticker == ticker.upper())
        if data_inicio:
            query = query.filter(Provento.data_pagamento >= data_inicio)
        if data_fim:
            query = query.filter(Provento.data_pagamento <= data_fim)

        result = query.order_by(Provento.data_pagamento).all()
        logger.info(
            "Consultados %d proventos para cliente_id=%d", len(result), cliente_id,
        )
        return result

    def get_by_id(self, provento_id: int) -> Provento | None:
        return self.db.query(Provento).filter(Provento.id == provento_id).first()

    def create(self, provento: Provento) -> Provento:
        self.db.add(provento)
        self.db.commit()
        self.db.refresh(provento)
        logger.info("Criado provento id=%d ticker=%s", provento.id, provento.ticker)
        return provento

    def update(self, provento: Provento, data: dict) -> Provento:
        for key, value in data.items():
            if value is not None:
                setattr(provento, key, value)
        self.db.commit()
        self.db.refresh(provento)
        logger.info("Atualizado provento id=%d", provento.id)
        return provento

    def delete(self, provento: Provento) -> None:
        provento_id = provento.id
        self.db.delete(provento)
        self.db.commit()
        logger.info("Deletado provento id=%d", provento_id)

    def get_tickers_by_cliente(self, cliente_id: int) -> list[str]:
        rows = (
            self.db.query(Provento.ticker)
            .filter(Provento.cliente_id == cliente_id)
            .distinct()
            .order_by(Provento.ticker)
            .all()
        )
        return [row[0] for row in rows]