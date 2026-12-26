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
| 2.0 | Memória e histórico |
| 3.0 | Agente orientado a objetivos |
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
