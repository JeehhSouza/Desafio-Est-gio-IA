from tools import historico_cliente, operacoes_do_dia, perfil_canal

class Agente:
    def __init__(self, cliente_id):
        self.cliente_id = cliente_id

    def analisar(self, data=None):
        resultados = {}

        # Consulta o histórico geral sempre
        resultados['historico'] = historico_cliente(self.cliente_id)

        # Consulta operações do dia se data foi informada
        if data:
            resultados['operacoes_dia'] = operacoes_do_dia(self.cliente_id, data)
        else:
            resultados['operacoes_dia'] = None

        # Consulta perfil de canal
        resultados['perfil_canal'] = perfil_canal(self.cliente_id)

        return resultados
