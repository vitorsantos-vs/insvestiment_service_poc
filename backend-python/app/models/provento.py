from sqlalchemy import Column, Date, Float, Integer, String

from app.database import Base


class Provento(Base):
    __tablename__ = "proventos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    cliente_id = Column(Integer, nullable=False, index=True)
    ticker = Column(String(10), nullable=False, index=True)
    quantidade = Column(Integer, nullable=False)
    div_por_acao = Column(Float, nullable=False)
    data_pagamento = Column(Date, nullable=False)

    @property
    def total_receber(self) -> float:
        return round(self.quantidade * self.div_por_acao, 2)

    def __repr__(self) -> str:
        return (
            f"<Provento(id={self.id}, ticker='{self.ticker}', "
            f"qtd={self.quantidade}, total={self.total_receber})>"
        )