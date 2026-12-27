# Laboratório de Agentes Inteligentes

Projeto prático de pesquisa de **Roberto Dias** — retomada, em implementação,
do tema da dissertação de mestrado de 1998: *Uma Introdução a Agentes
Inteligentes com Ênfase nos Aspectos de Comunicação* (PUC-Campinas).

O projeto começa com um agente clássico em Python puro, evolui para um agente
com LLM e, finalmente, para um sistema multiagente com comunicação,
facilitação e mediação semântica.

## Roteiro de dez etapas

| Etapa | Atividade | Estado |
|---|---|---|
| 1 | Criar um agente inteligente simples em Python | ✅ Laboratório 01 |
| 2 | Adicionar ferramentas ao agente | |
| 3 | Implementar dois agentes que trocam mensagens | |
| 4 | Introduzir um agente coordenador | |
| 5 | Implementar memória persistente | |
| 6 | Registrar e controlar os diálogos | |
| 7 | Implementar MCP | |
| 8 | Implementar A2A | |
| 9 | Introduzir mediação semântica | |
| 10 | Realizar experimentos científicos | |

Cada etapa envolve objetivo, fundamentação, código comentado, execução,
validação e documentação.

## Laboratório 01 — Agente de controle de temperatura

Agente reativo simples: percebe uma leitura de temperatura, aplica regras
condicionais e altera o estado simulado do ar-condicionado.
Faixa de conforto: 23 °C a 25 °C.

- `laboratorio_01_agente_temperatura.py` — código Python puro, sem bibliotecas
- `laboratorio_01_agente_temperatura.ipynb` — notebook para o Google Colab

Executar:

```bash
python3 laboratorio_01_agente_temperatura.py
```

Resultado com a sequência [32, 28, 24, 22, 26]:

| Temperatura | Decisão | Ar ligado? |
|---|---|---|
| 32 °C | LIGAR | Sim |
| 28 °C | LIGAR | Sim |
| 24 °C | MANTER | Sim |
| 22 °C | DESLIGAR | Não |
| 26 °C | LIGAR | Sim |

### Limitações

O mecanismo de decisão é reativo, baseado em regras condicionais. Mantém o
estado do aparelho para executar a ação MANTER. Não possui aprendizagem,
planejamento, linguagem natural ou comunicação com outros agentes.

## Próximas versões

| Versão | Evolução proposta |
|---|---|
| 1.0 | Agente reativo simples |
| 2.0 | Memória e histórico | ✅ Laboratório 02 |
| 3.0 | Agente orientado a objetivos | ✅ Laboratório 03 |
| 4.0 | Aprendizagem |
| 5.0 | Comunicação |
| 6.0 | Agente com LLM |
| 7.0 | Sistema multiagente |
| 8.0 | Integração com MCP e A2A |

## Aplicação-alvo

Uma equipe de agentes pesquisadores: o coordenador distribui tarefas; o
pesquisador localiza artigos; o analista examina o conteúdo; o revisor
verifica evidências. Uma base de conhecimento registra artigos, referências
e resultados.

Tecnologias previstas: Python e Google Colab no início; API de LLM, CrewAI,
LangGraph, SQLite, MCP, A2A, Streamlit e GitHub nas etapas posteriores,
conforme a necessidade.

## Aplicação web

`app.py` é a interface Streamlit do Laboratório 01: qualquer pessoa ajusta a
temperatura, executa o ciclo do agente e vê a decisão e o histórico, sem
precisar de código. Publicada no Streamlit Community Cloud a partir deste
repositório.


## Laboratório 02 — Agente com memória e histórico

Evolução do Laboratório 01: o agente continua reativo, mas agora lembra.
Registra cada ciclo, sabe a temperatura anterior, detecta a tendência
(subindo, descendo, estável) e conta quantas vezes ligou e desligou o ar.

- `laboratorio_02_agente_memoria.py` — código Python puro, sem bibliotecas
- `laboratorio_02_agente_memoria.ipynb` — notebook para o Google Colab
- `app_agente2.py` — aplicação web Streamlit do Agente 2

Resultado com a mesma sequência do Laboratório 01, [32, 28, 24, 22, 26]:

| Temperatura | Tendência | Decisão | Ar ligado? |
|---|---|---|---|
| 32 °C | sem histórico | LIGAR | Sim |
| 28 °C | descendo | LIGAR | Sim |
| 24 °C | descendo | MANTER | Sim |
| 22 °C | descendo | DESLIGAR | Não |
| 26 °C | subindo | LIGAR | Sim |

Resumo da memória: 5 ciclos, mínima 22, máxima 32, média 26,4,
ligou 2 vezes, desligou 1.

Limitação: o agente lembra, mas ainda não usa a memória para decidir
diferente — a decisão continua só pela temperatura atual. É o passo da
versão 3.0: agente orientado a objetivos.


## Laboratório 03 — Agente orientado a objetivos

O agente agora tem um objetivo explícito: manter a temperatura entre 23 e
25 °C gastando o mínimo de energia. Ele usa a memória para prever o
próximo ciclo e só liga o ar quando o objetivo está ameaçado. Se a
temperatura está fora da faixa, mas descendo e com previsão de voltar
sozinha, ele **aguarda** em vez de ligar.

- `laboratorio_03_agente_objetivos.py` — código Python puro, sem bibliotecas
- `laboratorio_03_agente_objetivos.ipynb` — notebook para o Google Colab
- `app_agente3.py` — aplicação web Streamlit do Agente 3

Dia simulado [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]:
ar ligado em 4 de 12 ciclos. No mesmo dia, o Agente 1 (reativo) mantém o
ar ligado em 8 de 12 — o Agente 3 gasta metade, porque esperar também é
uma decisão.

Limitação: a previsão repete a última variação e o agente não aprende com
os próprios erros. É o passo da versão 4.0: agente com aprendizagem.


## Laboratório 04 — Agente com aprendizagem

O agente orientado a objetivos agora aprende com a experiência: mantém uma
tabela com a variação típica da temperatura em cada horário do dia e
corrige cada estimativa pelo erro de previsão
(`estimativa_nova = estimativa + taxa × erro`).

- `laboratorio_04_agente_aprendizagem.py` — código Python puro, sem bibliotecas
- `laboratorio_04_agente_aprendizagem.ipynb` — notebook para o Google Colab
- `app_agente4.py` — aplicação web Streamlit do Agente 4

O mesmo dia simulado, rodado 5 vezes:

| Rodada | Erro médio de previsão | Ciclos com ar ligado |
|---|---|---|
| 1 | 1,45 °C | 8 de 12 |
| 2 | 0,73 °C | 5 de 12 |
| 3 | 0,34 °C | 6 de 12 |
| 4 | 0,15 °C | 6 de 12 |
| 5 | 0,10 °C | 6 de 12 |

Três lições, descobertas executando o laboratório:

1. **Representação importa.** Aprender uma variação média única apaga o
   padrão (sobe de manhã, desce à tarde). Aprender por horário funciona.
2. **Previsão precisa não é decisão boa.** A 27 °C, a previsão precisa do
   próximo ciclo é 26 °C, ainda fora da faixa; em dois ciclos chega a
   25 °C sozinha. A decisão AGUARDAR olha um horizonte de 2 ciclos.
3. **Objetivos competem.** Aprendendo, o agente antecipa e liga o ar ainda
   dentro da faixa. Protege o conforto, custa energia: 6 ciclos de gasto,
   contra 4 do Agente 3. Conforto ou economia é uma escolha de valor, não
   um cálculo.


## Laboratório 05 — Agente com capacidade de comunicação

O agente deixa de estar sozinho. Três agentes trocam mensagens
estruturadas, no espírito das linguagens de comunicação de agentes dos
anos 1990 (KQML e FIPA-ACL, tema da dissertação de mestrado do autor,
PUC-Campinas, 1998): toda mensagem tem remetente, destinatário, ato
comunicativo (performatica), conteúdo e identificador da conversa.

- **Sensor** percebe e informa: `INFORM(temperatura)`
- **Controlador** decide (objetivo + aprendizagem dos Laboratórios 03 e
  04) e requisita: `REQUEST(acao)`
- **Atuador** executa e confirma: `CONFIRM(estado)`

- `laboratorio_05_agente_comunicacao.py` — código Python puro, sem bibliotecas
- `laboratorio_05_agente_comunicacao.ipynb` — notebook para o Google Colab
- `app_agente5.py` — aplicação web Streamlit do Agente 5

Cada ciclo é uma conversa de três mensagens com o mesmo identificador.
O comportamento é o mesmo do Laboratório 04 (gasto 8, depois 5, depois
6; erro de previsão caindo); o que muda é a arquitetura: perceber,
decidir e agir viraram agentes separados, que só se conhecem pelas
mensagens, e o canal guarda o registro auditável da conversa.

Limitação: os três agentes rodam no mesmo processo e confiam uns nos
outros. Não há negociação, recusa nem mentira. É o passo das versões
7.0 e 8.0: sistema multiagente, depois integrado por MCP e A2A — os
protocolos que, em 2025-2026, retomaram exatamente este problema.
