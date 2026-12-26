"""
Laboratório 01 — Agente de controle de temperatura (aplicação web)
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Interface Streamlit sobre a mesma classe AgenteTemperatura do laboratório.
Rodar local:  streamlit run app.py
Publicar:     Streamlit Community Cloud, a partir deste repositório.
"""

import streamlit as st


class AgenteTemperatura:
    """Agente reativo simples: perceber -> decidir -> agir."""

    def __init__(self):
        self.temperatura = 0
        self.ar_ligado = False

    def perceber(self, temperatura):
        self.temperatura = temperatura

    def decidir(self):
        if self.temperatura > 25:
            return "LIGAR"
        elif self.temperatura < 23:
            return "DESLIGAR"
        else:
            return "MANTER"

    def agir(self, acao):
        if acao == "LIGAR":
            self.ar_ligado = True
        elif acao == "DESLIGAR":
            self.ar_ligado = False

    def executar(self, temperatura):
        self.perceber(temperatura)
        acao = self.decidir()
        self.agir(acao)
        return acao


st.set_page_config(page_title="Agente 1 — Controle de Temperatura", page_icon="🌡️")

st.title("🌡️ Agente 1 — Controle de Temperatura")
st.caption(
    "Laboratório 01 da Pesquisa IA / Agentes Inteligentes — Roberto Dias. "
    "Agente reativo em Python: percebe a temperatura, decide e age sobre o "
    "ar-condicionado simulado. Faixa de conforto: 23 °C a 25 °C."
)

if "agente" not in st.session_state:
    st.session_state.agente = AgenteTemperatura()
    st.session_state.historico = []

agente = st.session_state.agente

temperatura = st.slider("Temperatura percebida (°C)", min_value=10, max_value=40, value=28)

if st.button("Executar ciclo do agente", type="primary"):
    decisao = agente.executar(temperatura)
    st.session_state.historico.append(
        {
            "Temperatura (°C)": temperatura,
            "Decisão": decisao,
            "Ar ligado?": "Sim" if agente.ar_ligado else "Não",
        }
    )

col1, col2 = st.columns(2)
col1.metric("Estado do ar-condicionado", "LIGADO" if agente.ar_ligado else "DESLIGADO")
col2.metric("Ciclos executados", len(st.session_state.historico))

if st.session_state.historico:
    st.subheader("Histórico de ciclos")
    st.table(st.session_state.historico)

    if st.button("Reiniciar agente"):
        st.session_state.agente = AgenteTemperatura()
        st.session_state.historico = []
        st.rerun()

st.divider()
st.markdown(
    "**Como o agente decide:** acima de 25 °C, LIGAR; abaixo de 23 °C, "
    "DESLIGAR; entre 23 °C e 25 °C, MANTER o estado atual. "
    "É um agente reativo, sem memória de temperaturas anteriores, sem "
    "aprendizagem e sem comunicação com outros agentes — a versão 1.0 de um "
    "roteiro que evolui até um sistema multiagente com MCP e A2A."
)
st.markdown(
    "Código-fonte e roteiro completo: "
    "[github.com/robertodias-agentes/Agente-1]"
    "(https://github.com/robertodias-agentes/Agente-1)"
)
