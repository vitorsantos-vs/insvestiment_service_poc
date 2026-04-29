# Investment Service POC

Prova de Conceito (POC) de uma plataforma de investimentos para visualizacao de custodia e calculo de proventos.

## O que o projeto faz

* **Consolidacao de Carteira:** Exibe ativos em custodia integrados com dados de dividendos.
* **Calculo Automatico:** Motor em Python que processa o total de proventos a receber.
* **CRUD Completo:** Endpoints para criar, listar, atualizar e remover proventos.
* **Filtros Inteligentes:** Busca dinamica por ticker, intervalo de datas via API e no frontend.
* **Exportacao Leve:** Download de relatorios em CSV gerado diretamente no navegador.

## Estrutura do Projeto

```
insvestiment_service_poc/
|-- backend-python/          # API FastAPI
|   |-- app/
|   |   |-- main.py          # Entry point da aplicacao
|   |   |-- config.py        # Configuracoes via pydantic-settings
|   |   |-- database.py      # SQLite + SQLAlchemy
|   |   |-- seed.py          # Dados iniciais de exemplo
|   |   |-- models/          # SQLAlchemy models
|   |   |-- schemas/         # Pydantic schemas (request/response)
|   |   |-- repositories/    # Camada de acesso a dados
|   |   |-- services/        # Logica de negocio
|   |   |-- routes/          # Endpoints da API
|   |-- tests/               # Testes com pytest
|   |-- requirements.txt     # Dependencias de producao
|   |-- requirements-dev.txt # Dependencias de desenvolvimento
|   |-- pyproject.toml       # Configuracao de ferramentas (ruff, mypy, pytest)
|   |-- .env.example         # Template de variaveis de ambiente
|-- frontend-angular/        # Frontend Angular
|-- docs/                    # Diagramas de arquitetura
```

## Como rodar na maquina

### 1. Clonar o Repositorio

```bash
git clone https://github.com/vitorsantos-vs/insvestiment_service_poc.git
cd insvestiment_service_poc
```

### 2. Backend (Python + FastAPI)

Abra um terminal na pasta do backend:

```bash
cd backend-python

# Criar e ativar ambiente virtual
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# (Opcional) Instalar dependencias de desenvolvimento
pip install -r requirements-dev.txt

# Copiar arquivo de configuracao
cp .env.example .env

# Rodar a aplicacao
uvicorn app.main:app --reload
```

**API disponivel em:** http://localhost:8000/docs

**Endpoints disponiveis:**

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | `/api/custodia/{cliente_id}` | Posicao consolidada de proventos |
| GET | `/api/custodia/{cliente_id}?ticker=PETR4` | Filtrar por ticker |
| GET | `/api/custodia/{cliente_id}?data_inicio=2026-05-01&data_fim=2026-05-31` | Filtrar por data |
| GET | `/api/custodia/{cliente_id}/tickers` | Listar tickers em custodia |
| POST | `/api/custodia/` | Cadastrar novo provento |
| PATCH | `/api/custodia/{provento_id}` | Atualizar provento |
| DELETE | `/api/custodia/{provento_id}` | Remover provento |
| GET | `/health` | Health check |

### 3. Rodar Testes

```bash
cd backend-python

# Testes unitarios e de integracao
pytest

# Com cobertura
pytest --cov=app

# Linting
ruff check app/ tests/

# Type checking
mypy app/
```

### 4. Frontend (Angular)

Abra um novo terminal na pasta do frontend:

```bash
cd frontend-angular

# Instalar dependencias
npm install

# Iniciar servidor
ng serve
```

**Aplicacao disponivel em:** http://localhost:4200

---

## Arquitetura do Sistema

### Arquitetura Simplificada (POC Local)
![Diagrama da Arquitetura Simplificada](docs/arquitetura-poc-simplificada.png)

### Arquitetura Completa (Alvo AWS)
![Diagrama da Arquitetura AWS Completa](docs/arquitetura-poc-completa.png)

## Tecnologias

**Backend:**
- Python 3.11+
- FastAPI (framework web)
- SQLAlchemy (ORM)
- SQLite (banco de dados local)
- Pydantic (validacao de dados)
- pytest (testes)
- ruff (linting)
- mypy (type checking)

**Frontend:**
- Angular 21
- TypeScript
- RxJS

*Engenharia de Software Jr - POC Tecnica*