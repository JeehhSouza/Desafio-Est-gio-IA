# Desafio Técnico - Estágio Engenharia IA

## Descrição
Este projeto implementa um processo de prevenção à lavagem de dinheiro, combinando regras determinísticas com um modelo de linguagem (LLM). O sistema analisa dados financeiros dos clientes em diferentes níveis, identificando sinalizações para análise humana.

## Estrutura do Repositório
- `dados/`: contém os arquivos JSON dos dados Nível 1 e Nível 2.  
- `nivel_1/`: notebook com análise, limpeza e regras determinísticas do Nível 1.  
- `nivel_2/`: código das ferramentas, agente, execução em lote e confronto entre regras e modelo.  
- `nivel_3/`: fluxo multiagente aplicado como diferenciais do desafio.  
- `outputs/`: arquivos gerados com resultados da execução em lote do agente.  
- `docs/`: documentação sobre decisões e uso da IA.  
- `ENTREGA.yaml`: auto declaração do que foi implementado.

## Como Rodar
1. Configure um interpretador Python com pandas instalado.  
2. Execute os notebooks na seguinte ordem:  
   - `nivel_1/nivel_1.ipynb`  
   - `nivel_2/nivel_2.ipynb`  
   - `nivel_3/nivel_3.ipynb`  
3. No Nível 2 e 3, execute código para geração e salvamento dos resultados em `outputs/`.

## Resultados
- Os principais resultados da análise estão salvos em:  
  `outputs/resultados_lote.json` (execução em lote do agente)  
  `outputs/confronto.csv` (comparação entre regras e agente)  
- Decisões, justificativas e aprendizados estão documentados em `docs/DECISOES.md`.

---

Se tiver dúvidas ou quiser rodar novamente algum passo, os notebooks possuem comentários e instruções para facilitar o uso.
