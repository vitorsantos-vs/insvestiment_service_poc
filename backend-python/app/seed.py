"""Popula o banco de dados com dados iniciais de exemplo."""

import logging
from datetime import date

from sqlalchemy.orm import Session

from app.models.provento import Provento

logger = logging.getLogger(__name__)

DADOS_INICIAIS: list[dict] = [
    {
        "cliente_id": 1,
        "ticker": "ITUB4",
        "quantidade": 1500,
        "div_por_acao": 0.55,
        "data_pagamento": date(2026, 5, 10),
    },
    {
        "cliente_id": 1,
        "ticker": "VALE3",
        "quantidade": 500,
        "div_por_acao": 2.10,
        "data_pagamento": date(2026, 6, 15),
    },
    {
        "cliente_id": 1,
        "ticker": "PETR4",
        "quantidade": 2000,
        "div_por_acao": 1.15,
        "data_pagamento": date(2026, 5, 20),
    },
    {
        "cliente_id": 1,
        "ticker": "BBAS3",
        "quantidade": 800,
        "div_por_acao": 0.80,
        "data_pagamento": date(2026, 7, 1),
    },
    {
        "cliente_id": 1,
        "ticker": "BBDC4",
        "quantidade": 2500,
        "div_por_acao": 0.17,
        "data_pagamento": date(2026, 5, 2),
    },
    {
        "cliente_id": 1,
        "ticker": "WEGE3",
        "quantidade": 400,
        "div_por_acao": 0.35,
        "data_pagamento": date(2026, 8, 14),
    },
    {
        "cliente_id": 1,
        "ticker": "EGIE3",
        "quantidade": 600,
        "div_por_acao": 1.25,
        "data_pagamento": date(2026, 6, 30),
    },
    {
        "cliente_id": 1,
        "ticker": "TAEE11",
        "quantidade": 350,
        "div_por_acao": 1.10,
        "data_pagamento": date(2026, 5, 25),
    },
]


def seed_database(db: Session) -> None:
    count = db.query(Provento).count()
    if count > 0:
        logger.info("Banco ja contem %d registros, seed ignorado.", count)
        return

    for dados in DADOS_INICIAIS:
        provento = Provento(**dados)
        db.add(provento)

    db.commit()
    logger.info("Seed concluido: %d proventos inseridos.", len(DADOS_INICIAIS))