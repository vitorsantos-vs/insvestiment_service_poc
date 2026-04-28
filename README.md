# 📊 Investment Service POC

Prova de Conceito (POC) de uma plataforma de investimentos para visualização de custódia e cálculo de proventos.

## 📝 O que o projeto faz
* **Consolidação de Carteira:** Exibe ativos em custódia integrados com dados de dividendos.
* **Cálculo Automático:** Motor em Python que processa o total de proventos a receber.
* **Filtros Inteligentes:** Busca dinâmica por ticker de ativo.
* **Exportação Leve:** Download de relatórios em CSV gerado diretamente no navegador (performance otimizada).

## 🛠️ Como rodar na máquina

### 1. Clonar o Repositório

```bash
git clone [https://github.com/seu-usuario/insvestiment_service_poc.git](https://github.com/seu-usuario/insvestiment_service_poc.git)
cd insvestiment_service_poc
```

### 2. Backend (Python + FastAPI)
Abra um terminal na pasta do backend:

```bash
# Criar e ativar ambiente virtual
python -m venv venv
source venv/Scripts/activate  # No Windows use: venv\Scripts\activate

# Instalar dependências e rodar
pip install fastapi uvicorn
uvicorn main:app --reload
```
📍 **API disponível em:** http://localhost:8000/docs

### 3. Frontend (Angular)
Abra um novo terminal na pasta do frontend:

```bash
# Instalar dependências
npm install

# Iniciar servidor
ng serve
```
📍 **Aplicação disponível em:** http://localhost:4200

---
## 🏗️ Arquitetura do Sistema

Abaixo estão os diagramas representando a evolução da arquitetura deste projeto, desde a execução local até o ambiente alvo na nuvem.

### Arquitetura Simplificada (POC Local)
![Diagrama da Arquitetura Simplificada](docs/arquitetura-poc-simplificada.png)

### Arquitetura Completa (Alvo AWS)
![Diagrama da Arquitetura AWS Completa](docs/arquitetura-poc-completa.png)

*Engenhario de Software Jr - POC Técnica*