import pandas as pd

def confronto_regras_agente(df_regras, df_agente_resultados):
    """
    Recebe:
        df_regras: DataFrame com flags determinísticas (fracionamento, valor_atipico)
        df_agente_resultados: DataFrame com resultados do agente (campo nivel_risco assumido)
    
    Retorna um DataFrame com comparação, taxa de concordância e divergências.
    """

    # Exemplo: marcar risco alto se sinalizado por qualquer regra
    df_regras['risco_regra'] = (df_regras['fracionamento'] | df_regras['valor_atipico']).astype(int)

    # Unir com dados do agente pelo cliente_id
    df_confronto = df_regras.merge(df_agente_resultados, on='cliente_id', how='left')

    # Coluna concordância: 1 se concorda, 0 se discordam
    df_confronto['concordancia'] = (df_confronto['risco_regra'] == df_confronto['nivel_risco']).astype(int)

    taxa_concordancia = df_confronto['concordancia'].mean()

    print(f"Taxa de concordância: {taxa_concordancia:.2%}")

    # Exibir divergências para análise
    divergencias = df_confronto[df_confronto['concordancia'] == 0]

    print(f"Divergências encontradas: {len(divergencias)}")

    return df_confronto, divergencias
