from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI(title="Investment Hub API", description="POC de Custódia Integrada")

# Configuração de CORS para permitir requisições do Angular (localhost:4200)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock de Dados (Simulando o Mainframe/Banco de Dados Legado)
DADOS_CUSTODIA_LEGADO = [
    {'cliente_id': 1, 'ticker': 'ITUB4', 'quantidade': 1000, 'div_por_acao': 0.55, 'data_pagamento': '2026-05-10'},
    {'cliente_id': 1, 'ticker': 'VALE3', 'quantidade': 500, 'div_por_acao': 2.10, 'data_pagamento': '2026-06-15'},
    {'cliente_id': 1, 'ticker': 'PETR4', 'quantidade': 2000, 'div_por_acao': 1.15, 'data_pagamento': '2026-05-20'},
    {'cliente_id': 1, 'ticker': 'BBAS3', 'quantidade': 300, 'div_por_acao': 0.80, 'data_pagamento': '2026-07-01'}
]

def processar_proventos_lambda(cliente_id: int):
    """Função que simula o core business da nossa AWS Lambda"""
    dados_cliente = [d for d in DADOS_CUSTODIA_LEGADO if d['cliente_id'] == cliente_id]
    df = pd.DataFrame(dados_cliente)

    if df.empty:
        return []

    # Regra de Negócio: Transformação e Cálculo
    df['total_receber'] = df['quantidade'] * df['div_por_acao']

    return df.to_dict(orient='records')

@app.get("/api/custodia/{cliente_id}", summary="Busca a posição consolidada de proventos de um cliente")
def get_custodia(cliente_id: int):
    try:
        resultado = processar_proventos_lambda(cliente_id)
        return {"status": "sucesso", "dados": resultado}
    except Exception as e:
        return {"status": "erro", "mensagem": str(e)}