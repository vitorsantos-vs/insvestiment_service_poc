from fastapi.testclient import TestClient


class TestGetCustodia:
    def test_get_custodia_sucesso(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "sucesso"
        assert data["quantidade_ativos"] == 8
        assert data["total_proventos"] > 0
        assert len(data["dados"]) == 8

    def test_get_custodia_campos_retornados(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1")
        provento = response.json()["dados"][0]

        assert "id" in provento
        assert "cliente_id" in provento
        assert "ticker" in provento
        assert "quantidade" in provento
        assert "div_por_acao" in provento
        assert "data_pagamento" in provento
        assert "total_receber" in provento

    def test_get_custodia_cliente_sem_dados(self, client: TestClient) -> None:
        response = client.get("/api/custodia/999")

        assert response.status_code == 200
        data = response.json()
        assert data["quantidade_ativos"] == 0
        assert data["total_proventos"] == 0
        assert data["dados"] == []

    def test_filtrar_por_ticker(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1?ticker=PETR4")

        assert response.status_code == 200
        data = response.json()
        assert data["quantidade_ativos"] == 1
        assert data["dados"][0]["ticker"] == "PETR4"

    def test_filtrar_por_ticker_inexistente(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1?ticker=XXXX4")

        assert response.status_code == 200
        data = response.json()
        assert data["quantidade_ativos"] == 0

    def test_filtrar_por_data(self, client: TestClient) -> None:
        response = client.get(
            "/api/custodia/1?data_inicio=2026-05-01&data_fim=2026-05-31",
        )

        assert response.status_code == 200
        data = response.json()
        for provento in data["dados"]:
            assert "2026-05" in provento["data_pagamento"]


class TestGetTickers:
    def test_listar_tickers(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1/tickers")

        assert response.status_code == 200
        tickers = response.json()
        assert len(tickers) == 8
        assert "ITUB4" in tickers


class TestCreateProvento:
    def test_criar_provento(self, client: TestClient) -> None:
        payload = {
            "cliente_id": 1,
            "ticker": "abev3",
            "quantidade": 300,
            "div_por_acao": 0.25,
            "data_pagamento": "2026-09-01",
        }
        response = client.post("/api/custodia/", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data["ticker"] == "ABEV3"
        assert data["total_receber"] == 75.0

    def test_criar_provento_validacao_ticker(self, client: TestClient) -> None:
        payload = {
            "cliente_id": 1,
            "ticker": "AB",
            "quantidade": 100,
            "div_por_acao": 0.10,
            "data_pagamento": "2026-09-01",
        }
        response = client.post("/api/custodia/", json=payload)

        assert response.status_code == 422

    def test_criar_provento_validacao_quantidade(self, client: TestClient) -> None:
        payload = {
            "cliente_id": 1,
            "ticker": "ABEV3",
            "quantidade": -1,
            "div_por_acao": 0.10,
            "data_pagamento": "2026-09-01",
        }
        response = client.post("/api/custodia/", json=payload)

        assert response.status_code == 422

    def test_criar_provento_validacao_div_negativo(self, client: TestClient) -> None:
        payload = {
            "cliente_id": 1,
            "ticker": "ABEV3",
            "quantidade": 100,
            "div_por_acao": -0.50,
            "data_pagamento": "2026-09-01",
        }
        response = client.post("/api/custodia/", json=payload)

        assert response.status_code == 422


class TestUpdateProvento:
    def test_atualizar_provento(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1")
        provento_id = response.json()["dados"][0]["id"]

        response = client.patch(
            f"/api/custodia/{provento_id}", json={"quantidade": 5000},
        )

        assert response.status_code == 200
        assert response.json()["quantidade"] == 5000

    def test_atualizar_provento_inexistente(self, client: TestClient) -> None:
        response = client.patch(
            "/api/custodia/99999", json={"quantidade": 100},
        )

        assert response.status_code == 404


class TestDeleteProvento:
    def test_deletar_provento(self, client: TestClient) -> None:
        response = client.get("/api/custodia/1")
        provento_id = response.json()["dados"][0]["id"]

        response = client.delete(f"/api/custodia/{provento_id}")

        assert response.status_code == 200
        assert response.json()["status"] == "sucesso"

        response = client.get("/api/custodia/1")
        assert response.json()["quantidade_ativos"] == 7

    def test_deletar_provento_inexistente(self, client: TestClient) -> None:
        response = client.delete("/api/custodia/99999")

        assert response.status_code == 404


class TestHealthCheck:
    def test_health(self, client: TestClient) -> None:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}