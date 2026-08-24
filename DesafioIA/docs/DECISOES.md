# Decisões do Projeto

## 1. Limpeza dos Dados
Nos dados, achei alguns probleminhas, como registros duplicados, datas faltando e moedas diferentes. Pra resolver, tirei os duplicados usando o ID, removi as linhas que não tinham data porque não dava pra analisar direito, e converti os valores em dólar para real usando a taxa que foi passada pra gente.

## 2. Implementação das Regras Determinísticas
Fiz duas regras básicas:  
- A primeira flagra clientes que fizeram 3 ou mais operações no mesmo dia que juntas passam de 50 mil reais, mas nenhuma sozinha passa de 20 mil.  
- A segunda marca operações com valor muito acima da mediana (5 vezes mais), só pros clientes que fizeram pelo menos 4 operações.  
Escolhi essas regras porque achei que são boas pra pegar movimentação suspeita sem exagerar.

## 3. Desenvolvimento do Agente
Criei um agente que consulta dados do cliente com as ferramentas que fizemos: histórico, operações do dia, e perfil de uso dos canais. O agente decide o nível de risco baseado no volume movimentado e tenta equilibrar para não acusar demais nem deixar passar o que precisa.

## 4. Análise do Confronto
Quando comparei o que o agente apontou com as regras, a concordância foi baixa, tinham muitos casos diferentes. Analisei alguns e percebi que o agente avaliou o contexto mais amplo, enquanto as regras são mais rígidas. Essa análise ajudou a entender os pontos fortes e os ajustes que precisarei fazer.

## 5. Próximos Passos / Melhorias
Se tivesse mais tempo, queria melhorar o agente com aprendizado de máquina, melhorar as regras, e também deixar a execução mais rápida e escalável pra trabalhar com bases maiores.

## 6. Uso de IA / LLM
Usei modelos de linguagem para ajudar a interpretar casos complexos e gerar um parecer bem escrito. A IA ajudou bastante na análise qualitativa, principalmente quando os dados são mais subjetivos.
