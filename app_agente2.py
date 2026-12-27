"""
Laboratório 02 — Agente com memória e histórico (aplicação web)
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Interface Streamlit sobre a classe AgenteTemperaturaMemoria.
Rodar local:  streamlit run app_agente2.py
Publicar:     Streamlit Community Cloud, a partir deste repositório,
              com Main file path = app_agente2.py
"""

import streamlit as st


class AgenteTemperaturaMemoria:
    """Agente reativo com memória: registra ciclos, tendência e contadores."""

    def __init__(self, limite_inferior=23, limite_superior=25):
        self.limite_inferior = limite_inferior
        self.limite_superior = limite_superior
        self.temperatura = None
        self.ar_ligado = False
        self.historico = []
        self.vezes_ligou = 0
        self.vezes_desligou = 0

    def perceber(self, temperatura):
        self.temperatura = temperatura

    def temperatura_anterior(self):
        if not self.historico:
            return None
        return self.historico[-1]["temperatura"]

    def tendencia(self):
        anterior = self.temperatura_anterior()
        if anterior is None:
            return "sem histórico"
        if self.temperatura > anterior:
            return "subindo"
        if self.temperatura < anterior:
            return "descendo"
        return "estável"

    def decidir(self):
        if self.temperatura > self.limite_superior:
            return "LIGAR"
        if self.temperatura < self.limite_inferior:
            return "DESLIGAR"
        return "MANTER"

    def agir(self, acao):
        tendencia = self.tendencia()
        if acao == "LIGAR" and not self.ar_ligado:
            self.ar_ligado = True
            self.vezes_ligou += 1
        elif acao == "DESLIGAR" and self.ar_ligado:
            self.ar_ligado = False
            self.vezes_desligou += 1
        self.historico.append(
            {
                "ciclo": len(self.historico) + 1,
                "temperatura": self.temperatura,
                "tendencia": tendencia,
                "decisao": acao,
                "ar_ligado": self.ar_ligado,
            }
        )

    def executar(self, temperatura):
        self.perceber(temperatura)
        acao = self.decidir()
        self.agir(acao)
        return acao


st.set_page_config(page_title="Agente 2 — Memória e Histórico", page_icon="🧠")

st.title("🧠 Agente 2 — Memória e Histórico")
st.caption(
    "Laboratório 02 da Pesquisa IA / Agentes Inteligentes — Roberto Dias. "
    "Evolução do Agente 1: o agente continua reativo, mas agora lembra — "
    "registra cada ciclo, percebe a tendência da temperatura e conta "
    "quantas vezes ligou e desligou o ar. Faixa de conforto: 23 °C a 25 °C."
)

if "agente2" not in st.session_state:
    st.session_state.agente2 = AgenteTemperaturaMemoria()

agente = st.session_state.agente2

temperatura = st.slider("Temperatura percebida (°C)", min_value=10, max_value=40, value=28)

col_a, col_b = st.columns(2)
if col_a.button("Executar ciclo do agente", type="primary"):
    agente.executar(temperatura)
if col_b.button("Simular sequência do laboratório (32, 28, 24, 22, 26)"):
    for t in [32, 28, 24, 22, 26]:
        agente.executar(t)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Estado do ar", "LIGADO" if agente.ar_ligado else "DESLIGADO")
col2.metric("Ciclos", len(agente.historico))
col3.metric("Vezes que ligou", agente.vezes_ligou)
col4.metric("Vezes que desligou", agente.vezes_desligou)

if agente.historico:
    temperaturas = [c["temperatura"] for c in agente.historico]
    st.subheader("Memória do agente")
    st.line_chart({"temperatura": temperaturas})
    st.table(
        [
            {
                "Ciclo": c["ciclo"],
                "Temperatura (°C)": c["temperatura"],
                "Tendência": c["tendencia"],
                "Decisão": c["decisao"],
                "Ar ligado?": "Sim" if c["ar_ligado"] else "Não",
            }
            for c in agente.historico
        ]
    )
    st.markdown(
        f"**Resumo da memória:** mínima {min(temperaturas)} °C, "
        f"máxima {max(temperaturas)} °C, "
        f"média {round(sum(temperaturas) / len(temperaturas), 1)} °C."
    )
    if st.button("Reiniciar agente (apagar memória)"):
        st.session_state.agente2 = AgenteTemperaturaMemoria()
        st.rerun()

st.divider()
st.markdown(
    "**O que mudou em relação ao Agente 1:** memória de todos os ciclos, "
    "percepção de tendência e contadores de liga/desliga. "
    "O que ele ainda não faz: usar a memória para decidir diferente — "
    "a decisão continua só pela temperatura atual. É o passo da versão 3.0: "
    "agente orientado a objetivos."
)
st.markdown(
    "Código-fonte e roteiro completo: "
    "[github.com/robertodias-agentes/Agente-1]"
    "(https://github.com/robertodias-agentes/Agente-1)"
)
