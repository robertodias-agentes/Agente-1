"""
Laboratório 03 — Agente orientado a objetivos (aplicação web)
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Interface Streamlit sobre a classe AgenteObjetivos.
Rodar local:  streamlit run app_agente3.py
Publicar:     Streamlit Community Cloud, a partir deste repositório,
              com Main file path = app_agente3.py
"""

import streamlit as st


class AgenteObjetivos:
    """Agente com objetivo explícito: conforto com mínimo gasto de energia."""

    def __init__(self, faixa=(23, 25)):
        self.faixa_min, self.faixa_max = faixa
        self.objetivo = (
            f"manter a temperatura entre {self.faixa_min} e "
            f"{self.faixa_max} °C gastando o mínimo de energia"
        )
        self.temperatura = None
        self.ar_ligado = False
        self.historico = []
        self.ciclos_com_ar = 0

    def perceber(self, temperatura):
        self.temperatura = temperatura

    def variacao_recente(self):
        if not self.historico:
            return 0
        return self.temperatura - self.historico[-1]["temperatura"]

    def prever_proxima(self):
        return self.temperatura + self.variacao_recente()

    def objetivo_cumprido(self, temperatura):
        return self.faixa_min <= temperatura <= self.faixa_max

    def decidir(self):
        previsao = self.prever_proxima()
        if self.temperatura > self.faixa_max:
            if previsao <= self.faixa_max:
                return "AGUARDAR", f"{self.temperatura} °C descendo, previsão {previsao} °C: volta à faixa sem ligar"
            return "LIGAR", f"{self.temperatura} °C, previsão {previsao} °C: objetivo ameaçado"
        if self.temperatura < self.faixa_min:
            return "DESLIGAR", f"{self.temperatura} °C abaixo da faixa: desligar economiza"
        if previsao > self.faixa_max and not self.ar_ligado:
            return "LIGAR", f"{self.temperatura} °C dentro da faixa, mas previsão {previsao} °C: antecipar"
        return "MANTER", f"{self.temperatura} °C dentro da faixa, previsão {previsao} °C"

    def agir(self, acao, motivo):
        if acao == "LIGAR":
            self.ar_ligado = True
        elif acao in ("DESLIGAR", "AGUARDAR"):
            self.ar_ligado = False
        if self.ar_ligado:
            self.ciclos_com_ar += 1
        self.historico.append(
            {
                "ciclo": len(self.historico) + 1,
                "temperatura": self.temperatura,
                "decisao": acao,
                "motivo": motivo,
                "ar_ligado": self.ar_ligado,
            }
        )

    def executar(self, temperatura):
        self.perceber(temperatura)
        acao, motivo = self.decidir()
        self.agir(acao, motivo)
        return acao


st.set_page_config(page_title="Agente 3 — Objetivos", page_icon="🎯")

st.title("🎯 Agente 3 — Orientado a Objetivos")
st.caption(
    "Laboratório 03 da Pesquisa IA / Agentes Inteligentes — Roberto Dias. "
    "Objetivo do agente: manter a temperatura entre 23 e 25 °C gastando o "
    "mínimo de energia. Ele prevê o próximo ciclo e só liga o ar quando o "
    "objetivo está ameaçado — se a temperatura volta sozinha à faixa, ele aguarda."
)

if "agente3" not in st.session_state:
    st.session_state.agente3 = AgenteObjetivos()

agente = st.session_state.agente3

temperatura = st.slider("Temperatura percebida (°C)", min_value=10, max_value=40, value=28)

col_a, col_b = st.columns(2)
if col_a.button("Executar ciclo do agente", type="primary"):
    agente.executar(temperatura)
if col_b.button("Simular o dia do laboratório"):
    for t in [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]:
        agente.executar(t)

total = len(agente.historico)
dentro = sum(1 for c in agente.historico if agente.objetivo_cumprido(c["temperatura"]))

col1, col2, col3 = st.columns(3)
col1.metric("Estado do ar", "LIGADO" if agente.ar_ligado else "DESLIGADO")
col2.metric("Ciclos dentro da faixa", f"{dentro} de {total}")
col3.metric("Ciclos com ar ligado (gasto)", f"{agente.ciclos_com_ar} de {total}")

if agente.historico:
    st.subheader("Decisões do agente")
    st.line_chart({"temperatura": [c["temperatura"] for c in agente.historico]})
    st.table(
        [
            {
                "Ciclo": c["ciclo"],
                "Temperatura (°C)": c["temperatura"],
                "Decisão": c["decisao"],
                "Motivo": c["motivo"],
            }
            for c in agente.historico
        ]
    )
    st.markdown(
        "**Comparação:** no dia do laboratório, o Agente 1 (reativo) mantém o ar "
        "ligado em 8 de 12 ciclos; o Agente 3, em 4 de 12 — metade do gasto, "
        "porque esperar também é uma decisão."
    )
    if st.button("Reiniciar agente"):
        st.session_state.agente3 = AgenteObjetivos()
        st.rerun()

st.divider()
st.markdown(
    "**O que mudou em relação ao Agente 2:** objetivo explícito, previsão do "
    "próximo ciclo a partir da memória, decisão nova (AGUARDAR) e avaliação "
    "do objetivo com custo. Limitação: a previsão repete a última variação e "
    "o agente não aprende com os erros — passo da versão 4.0, aprendizagem."
)
st.markdown(
    "Código-fonte e roteiro completo: "
    "[github.com/robertodias-agentes/Agente-1]"
    "(https://github.com/robertodias-agentes/Agente-1)"
)
