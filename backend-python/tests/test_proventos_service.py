from datetime import date

from sqlalchemy.orm import Session

from app.schemas.provento import ProventoCreate, ProventoUpdate
from app.services.proventos_service import ProventosService


class TestProventosService:
    def test_criar_provento(self, db_session: Session) -> None:
        service = ProventosService(db_session)
        dados = ProventoCreate(
            cliente_id=1,
            ticker="PETR4",
            quantidade=1000,
            div_por_acao=1.50,
            data_pagamento=date(2026, 6, 15),
        )

        provento = service.criar_provento(dados)

        assert provento.id is not None
        assert provento.ticker == "PETR4"
        assert provento.quantidade == 1000
        assert provento.total_receber == 1500.0

    def test_listar_proventos_cliente(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=1)

        assert len(proventos) == 8
        tickers = {p.ticker for p in proventos}
        assert "ITUB4" in tickers
        assert "VALE3" in tickers

    def test_listar_proventos_cliente_inexistente(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=999)

        assert len(proventos) == 0

    def test_filtrar_por_ticker(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=1, ticker="PETR4")

        assert len(proventos) == 1
        assert proventos[0].ticker == "PETR4"

    def test_filtrar_por_data(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(
            cliente_id=1,
            data_inicio=date(2026, 5, 1),
            data_fim=date(2026, 5, 31),
        )

        for p in proventos:
            assert date(2026, 5, 1) <= p.data_pagamento <= date(2026, 5, 31)

    def test_calcular_total(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=1)
        total = service.calcular_total(proventos)

        assert total > 0
        expected = sum(p.quantidade * p.div_por_acao for p in proventos)
        assert total == round(expected, 2)

    def test_atualizar_provento(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=1, ticker="ITUB4")
        provento = proventos[0]

        update = ProventoUpdate(quantidade=2000)
        atualizado = service.atualizar_provento(provento, update)

        assert atualizado.quantidade == 2000
        assert atualizado.total_receber == 2000 * 0.55

    def test_atualizar_sem_dados(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos = service.listar_proventos(cliente_id=1, ticker="ITUB4")
        provento = proventos[0]
        qtd_original = provento.quantidade

        update = ProventoUpdate()
        atualizado = service.atualizar_provento(provento, update)

        assert atualizado.quantidade == qtd_original

    def test_deletar_provento(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        proventos_antes = service.listar_proventos(cliente_id=1)
        total_antes = len(proventos_antes)

        service.deletar_provento(proventos_antes[0])

        proventos_depois = service.listar_proventos(cliente_id=1)
        assert len(proventos_depois) == total_antes - 1

    def test_listar_tickers(self, seeded_db: Session) -> None:
        service = ProventosService(seeded_db)
        tickers = service.listar_tickers(cliente_id=1)

        assert len(tickers) == 8
        assert tickers == sorted(tickers)

    def test_total_receber_calculo(self, db_session: Session) -> None:
        service = ProventosService(db_session)
        dados = ProventoCreate(
            cliente_id=2,
            ticker="ABEV3",
            quantidade=100,
            div_por_acao=0.33,
            data_pagamento=date(2026, 7, 1),
        )

        provento = service.criar_provento(dados)
        assert provento.total_receber == 33.0