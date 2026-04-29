from datetime import date

from pydantic import BaseModel, Field, field_validator


class ProventoBase(BaseModel):
    cliente_id: int = Field(..., gt=0, description="ID do cliente", examples=[1])
    ticker: str = Field(
        ..., min_length=3, max_length=10, description="Codigo do ativo na B3",
        examples=["ITUB4"],
    )
    quantidade: int = Field(..., gt=0, description="Quantidade em custodia", examples=[1500])
    div_por_acao: float = Field(
        ..., gt=0, description="Dividendo por acao (R$)", examples=[0.55],
    )
    data_pagamento: date = Field(
        ..., description="Data prevista de pagamento", examples=["2026-05-10"],
    )

    @field_validator("ticker")
    @classmethod
    def ticker_uppercase(cls, v: str) -> str:
        return v.upper().strip()


class ProventoCreate(ProventoBase):
    pass


class ProventoUpdate(BaseModel):
    ticker: str | None = Field(None, min_length=3, max_length=10)
    quantidade: int | None = Field(None, gt=0)
    div_por_acao: float | None = Field(None, gt=0)
    data_pagamento: date | None = None

    @field_validator("ticker")
    @classmethod
    def ticker_uppercase(cls, v: str | None) -> str | None:
        if v is not None:
            return v.upper().strip()
        return v


class ProventoResponse(ProventoBase):
    id: int
    total_receber: float = Field(..., description="Total a receber (R$)")

    model_config = {"from_attributes": True}


class ProventoListResponse(BaseModel):
    status: str = "sucesso"
    total_proventos: float = Field(
        ..., description="Soma total de proventos a receber (R$)",
    )
    quantidade_ativos: int = Field(..., description="Numero de ativos na posicao")
    dados: list[ProventoResponse]


class MessageResponse(BaseModel):
    status: str
    mensagem: str