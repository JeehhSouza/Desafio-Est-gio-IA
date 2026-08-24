from dados.Dados_nivel_2.tools import historico_cliente, operacoes_do_dia, perfil_canal

class Triador:
    def __init__(self, clientes):
        self.clientes = clientes

    def decidir(self, cliente):
        # Decide se o cliente deve ser investigado
        # Aqui um exemplo simples: se tiver flag de sinalização, passa
        return cliente.get('flag_sinalizacao', False)

class Investigador:
    def analisar(self, cliente):
        id_cliente = cliente['id']
        historico = historico_cliente(id_cliente)

        # Exemplo de lógica simples para decisão de risco
        if historico['total_transacionado'] > 50000:
            risco = 'alto'
            justificativa = 'Alto volume detectado'
        else:
            risco = 'baixo'
            justificativa = 'Volume dentro do esperado'

        return {'nivel_risco': risco, 'justificativa': justificativa}

class Redator:
    def gerar_parecer(self, conclusao):
        # Gera um parecer textual a partir da conclusão da investigação
        return f"Cliente risco {conclusao['nivel_risco']}: {conclusao['justificativa']}"
