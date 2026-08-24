import os
import json
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
caminho_json = os.path.join(BASE_DIR, '..', '..', 'dados', 'dados_nivel_2.json')

with open(caminho_json, 'r') as f:
    dados = json.load(f)

df = pd.DataFrame(dados['operacoes'])
df['valor_brl'] = df.apply(lambda row: row['valor'] * dados['taxa_cambio_usd_brl'] if row['moeda'] == 'USD' else row['valor'], axis=1)

def historico_cliente(cliente_id):
    df_cliente = df[df['cliente_id'] == cliente_id]
    resumo = {
        'total_transacionado': df_cliente['valor_brl'].sum(),
        'qtde_operacoes': len(df_cliente),
        'canais_usados': df_cliente['canal'].value_counts().to_dict()
    }
    return resumo

def operacoes_do_dia(cliente_id, data):
    return df[(df['cliente_id'] == cliente_id) & (df['data'] == data)]

def perfil_canal(cliente_id):
    df_cliente = df[df['cliente_id'] == cliente_id]
    return df_cliente['canal'].value_counts(normalize=True).to_dict()
