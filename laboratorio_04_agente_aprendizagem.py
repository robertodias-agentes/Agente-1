"""
Laboratório 04 — Agente com aprendizagem
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Evolução do Laboratório 03: o agente orientado a objetivos agora APRENDE
com a experiência. A lição central: aprender exige representar bem o que
se quer aprender. A temperatura não muda "em média": ela sobe de manhã e
desce à tarde. Então o agente aprende a variação POR HORÁRIO do dia —
uma tabela de 12 posições, uma para cada ciclo, corrigida pelo erro de
previsão: estimativa_nova = estimativa + taxa * erro.

O experimento roda o MESMO dia simulado várias vezes. Na primeira rodada
o agente não sabe nada e gasta como o agente reativo; a cada repetição,
prevê melhor e decide melhor.

Segunda lição, descoberta executando este laboratório: prever com
precisão o próximo ciclo não basta para decidir bem. A 27 °C, a previsão
precisa diz 26 °C (ainda fora da faixa) e o agente ligaria o ar; mas em
dois ciclos a temperatura chega a 25 °C sozinha. Por isso a decisão
AGUARDAR olha um horizonte de 2 ciclos, usando as variações aprendidas
dos dois próximos horários.

Executar:  python3 laboratorio_04_agente_aprendizagem.py
"""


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
        print(f"Temperatura: {self.temperatura} °C | Decisão: {acao}")
        print(f"Motivo: {motivo}")
        print("------------------")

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


if __name__ == "__main__":
    dia = [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]
    agente = AgenteAprendizagem()

    for rodada in range(1, 6):
        print(f"\n########## Rodada {rodada}: o mesmo dia, de novo ##########\n")
        agente.historico = []
        agente.ciclos_com_ar = 0
        agente.erros = []
        agente.previsao_anterior = None
        agente.horario_anterior = None
        agente.ar_ligado = False
        for temperatura in dia:
            agente.executar(temperatura)
        agente.avaliar_objetivo()

    print("\nVariação aprendida por horário (°C/ciclo):")
    print([round(v, 1) for v in agente.variacao_por_horario])
