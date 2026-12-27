"""
Laboratório 04 — Agente com aprendizagem (aplicação web)
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Interface Streamlit sobre a classe AgenteAprendizagem.
Rodar local:  streamlit run app_agente4.py
Publicar:     Streamlit Community Cloud, a partir deste repositório,
              com Main file path = app_agente4.py
"""

import streamlit as st


class AgenteAprendizagem:
    def __init__(self, faixa=(23, 25), taxa_aprendizagem=0.5, ciclos_por_dia=12):
        self.faixa_min, self.faixa_max = faixa
        self.objetivo = (
            f"manter a temperatura entre {self.faixa_min} e "
            f"{self.faixa_max} °C gastando o mínimo de energia"
        )
        self.taxa = taxa_aprendizagem
        # O que o agente aprende: variação típica da temperatura em cada
        # horário do dia. Começa zerada: ele não sabe nada do ambiente.
        self.variacao_por_horario = [0.0] * ciclos_por_dia
        self.previsao_anterior = None
        self.horario_anterior = None
        self.temperatura = None
        self.ar_ligado = False
        self.historico = []
        self.ciclos_com_ar = 0
        self.erros = []
        self.ultimo_motivo = ""

    def perceber(self, temperatura):
        self.temperatura = temperatura

    @property
    def horario(self):
        return len(self.historico) % len(self.variacao_por_horario)

    # Aprendizagem: comparar a previsão passada com a realidade e corrigir
    # a estimativa daquele horário na direção do erro
    def aprender(self):
        if self.previsao_anterior is None:
            return
        erro = self.temperatura - self.previsao_anterior
        self.erros.append(abs(erro))
        self.variacao_por_horario[self.horario_anterior] += self.taxa * erro

    def prever_proxima(self):
        return round(self.temperatura + self.variacao_por_horario[self.horario], 1)

    # Horizonte de decisão: onde a temperatura estará em 2 ciclos,
    # somando as variações aprendidas dos dois próximos horários
    def prever_horizonte(self):
        n = len(self.variacao_por_horario)
        return round(
            self.temperatura
            + self.variacao_por_horario[self.horario]
            + self.variacao_por_horario[(self.horario + 1) % n],
            1,
        )

    def objetivo_cumprido(self, temperatura):
        return self.faixa_min <= temperatura <= self.faixa_max

    # Mesma decisão orientada a objetivos do Laboratório 03,
    # mas a previsão agora vem do que foi aprendido
    def decidir(self):
        previsao = self.prever_proxima()
        if self.temperatura > self.faixa_max:
            if self.prever_horizonte() <= self.faixa_max:
                return "AGUARDAR", f"{self.temperatura} °C, previsão em 2 ciclos {self.prever_horizonte()} °C: volta à faixa sem ligar"
            return "LIGAR", f"{self.temperatura} °C, previsão aprendida {previsao} °C: objetivo ameaçado"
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
                "ar_ligado": self.ar_ligado,
            }
        )
        self.ultimo_motivo = motivo

    def executar(self, temperatura):
        self.perceber(temperatura)
        self.aprender()                       # aprende com o ciclo passado
        acao, motivo = self.decidir()
        self.previsao_anterior = self.prever_proxima()
        self.horario_anterior = self.horario
        self.agir(acao, motivo)
        return acao

    def avaliar_objetivo(self):
        total = len(self.historico)
        dentro = sum(
            1 for c in self.historico if self.objetivo_cumprido(c["temperatura"])
        )
        erro_medio = round(sum(self.erros) / len(self.erros), 2) if self.erros else 0
        print("=== Avaliação do objetivo ===")
        print("Objetivo:", self.objetivo)
        print(f"Ciclos dentro da faixa: {dentro} de {total} ({round(100 * dentro / total)}%)")
        print(f"Ciclos com o ar ligado (gasto): {self.ciclos_com_ar} de {total}")
        print(f"Erro médio de previsão: {erro_medio} °C")
        return erro_medio

st.set_page_config(page_title="Agente 4 — Aprendizagem", page_icon="📚")

st.title("📚 Agente 4 — Com Aprendizagem")
st.caption(
    "Laboratório 04 da Pesquisa IA / Agentes Inteligentes — Roberto Dias. "
    "O agente aprende a variação típica da temperatura em cada horário do "
    "dia, corrigindo as estimativas pelo erro de previsão. Rode o mesmo "
    "dia várias vezes e veja o erro e o gasto caírem."
)

if "agente4" not in st.session_state:
    st.session_state.agente4 = AgenteAprendizagem()
    st.session_state.rodadas = []

agente = st.session_state.agente4
DIA = [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]

if st.button("Rodar o dia simulado (mais uma rodada de aprendizagem)", type="primary"):
    agente.historico = []
    agente.ciclos_com_ar = 0
    agente.erros = []
    agente.previsao_anterior = None
    agente.horario_anterior = None
    agente.ar_ligado = False
    for t in DIA:
        agente.executar(t)
    erro_medio = round(sum(agente.erros) / len(agente.erros), 2)
    st.session_state.rodadas.append(
        {
            "Rodada": len(st.session_state.rodadas) + 1,
            "Erro médio de previsão (°C)": erro_medio,
            "Ciclos com ar ligado": agente.ciclos_com_ar,
        }
    )

if st.session_state.rodadas:
    st.subheader("Aprendizagem ao longo das rodadas")
    st.table(st.session_state.rodadas)
    st.line_chart(
        {"erro médio (°C)": [r["Erro médio de previsão (°C)"] for r in st.session_state.rodadas]}
    )
    st.subheader("Variação aprendida por horário (°C/ciclo)")
    st.bar_chart({"variação": [round(v, 1) for v in agente.variacao_por_horario]})
    st.markdown(
        "O padrão aprendido: a temperatura sobe de manhã e desce à tarde. "
        "Na primeira rodada o agente gasta como o reativo (8 de 12); "
        "aprendendo, passa a aguardar quando a temperatura volta sozinha à faixa."
    )
    if st.button("Reiniciar aprendizagem (esquecer tudo)"):
        st.session_state.agente4 = AgenteAprendizagem()
        st.session_state.rodadas = []
        st.rerun()

st.divider()
st.markdown(
    "**Três lições:** representação importa (aprender por horário, não média); "
    "previsão precisa não é decisão boa (horizonte de 2 ciclos); objetivos "
    "competem (antecipar protege o conforto e custa energia)."
)
st.markdown(
    "Código-fonte e roteiro completo: "
    "[github.com/robertodias-agentes/Agente-1]"
    "(https://github.com/robertodias-agentes/Agente-1)"
)
