from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI(title="Investment Hub API", description="POC de Custódia Integrada")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DADOS_CUSTODIA_LEGADO = [
    {'cliente_id': 1, 'ticker': 'ITUB4', 'quantidade': 1500, 'div_por_acao': 0.55, 'data_pagamento': '2026-05-10'},
    {'cliente_id': 1, 'ticker': 'VALE3', 'quantidade': 500, 'div_por_acao': 2.10, 'data_pagamento': '2026-06-15'},
    {'cliente_id': 1, 'ticker': 'PETR4', 'quantidade': 2000, 'div_por_acao': 1.15, 'data_pagamento': '2026-05-20'},
    {'cliente_id': 1, 'ticker': 'BBAS3', 'quantidade': 800, 'div_por_acao': 0.80, 'data_pagamento': '2026-07-01'},
    {'cliente_id': 1, 'ticker': 'BBDC4', 'quantidade': 2500, 'div_por_acao': 0.17, 'data_pagamento': '2026-05-02'},
    {'cliente_id': 1, 'ticker': 'WEGE3', 'quantidade': 400, 'div_por_acao': 0.35, 'data_pagamento': '2026-08-14'},
    {'cliente_id': 1, 'ticker': 'EGIE3', 'quantidade': 600, 'div_por_acao': 1.25, 'data_pagamento': '2026-06-30'},
    {'cliente_id': 1, 'ticker': 'TAEE11', 'quantidade': 350, 'div_por_acao': 1.10, 'data_pagamento': '2026-05-25'}
]

def processar_proventos_lambda(cliente_id: int):
    dados_cliente = [d for d in DADOS_CUSTODIA_LEGADO if d['cliente_id'] == cliente_id]
    df = pd.DataFrame(dados_cliente)

    if df.empty:
        return []

    df['total_receber'] = df['quantidade'] * df['div_por_acao']

    return df.to_dict(orient='records')

@app.get("/api/custodia/{cliente_id}", summary="Busca a posição consolidada de proventos de um cliente")
def get_custodia(cliente_id: int):
    try:
        resultado = processar_proventos_lambda(cliente_id)
        return {"status": "sucesso", "dados": resultado}
    except Exception as e:
        return {"status": "erro", "mensagem": str(e)}