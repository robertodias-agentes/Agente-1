"""
Laboratório 03 — Agente orientado a objetivos
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Evolução do Laboratório 02: o agente agora tem um OBJETIVO explícito —
manter a temperatura na faixa de conforto (23 a 25 °C) gastando o mínimo
de energia. Para isso ele usa a memória: prevê a temperatura do próximo
ciclo a partir da tendência e só liga o ar quando o objetivo está ameaçado.

Diferença para o agente reativo: a decisão não é só "temperatura > 25,
ligar". Se está 26 °C mas descendo rápido, ele espera — o objetivo será
alcançado sem gastar energia. Se está 24 °C mas subindo rápido, ele
antecipa e liga antes de sair da faixa.

Executar:  python3 laboratorio_03_agente_objetivos.py
"""


class AgenteObjetivos:
    def __init__(self, faixa=(23, 25)):
        self.faixa_min, self.faixa_max = faixa
        self.objetivo = (
            f"manter a temperatura entre {self.faixa_min} e "
            f"{self.faixa_max} °C gastando o mínimo de energia"
        )
        self.temperatura = None
        self.ar_ligado = False
        self.historico = []
        self.ciclos_com_ar = 0        # medida de gasto de energia

    # Percepção do ambiente
    def perceber(self, temperatura):
        self.temperatura = temperatura

    # Memória: variação do ciclo mais recente (a tendência atual)
    def variacao_recente(self):
        if not self.historico:
            return 0
        return self.temperatura - self.historico[-1]["temperatura"]

    # Modelo do futuro: onde a temperatura estará no próximo ciclo?
    def prever_proxima(self):
        return self.temperatura + self.variacao_recente()

    # O objetivo está sendo cumprido agora?
    def objetivo_cumprido(self, temperatura):
        return self.faixa_min <= temperatura <= self.faixa_max

    # Decisão orientada ao objetivo: olha o presente E a previsão
    def decidir(self):
        previsao = self.prever_proxima()
        if self.temperatura > self.faixa_max:
            if previsao <= self.faixa_max:
                # Fora da faixa, mas voltando sozinha: esperar economiza
                return "AGUARDAR", f"{self.temperatura} °C descendo, previsão {previsao} °C: volta à faixa sem ligar"
            return "LIGAR", f"{self.temperatura} °C, previsão {previsao} °C: objetivo ameaçado"
        if self.temperatura < self.faixa_min:
            return "DESLIGAR", f"{self.temperatura} °C abaixo da faixa: desligar economiza"
        # Dentro da faixa: antecipar só se a previsão sair dela
        if previsao > self.faixa_max and not self.ar_ligado:
            return "LIGAR", f"{self.temperatura} °C dentro da faixa, mas previsão {previsao} °C: antecipar"
        return "MANTER", f"{self.temperatura} °C dentro da faixa, previsão {previsao} °C"

    # Execução da ação + registro na memória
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
        acao, motivo = self.decidir()
        self.agir(acao, motivo)
        return acao

    # Avaliação: o objetivo foi alcançado? A que custo?
    def avaliar_objetivo(self):
        total = len(self.historico)
        dentro = sum(
            1 for c in self.historico if self.objetivo_cumprido(c["temperatura"])
        )
        print("=== Avaliação do objetivo ===")
        print("Objetivo:", self.objetivo)
        print(f"Ciclos dentro da faixa: {dentro} de {total} ({round(100 * dentro / total)}%)")
        print(f"Ciclos com o ar ligado (gasto): {self.ciclos_com_ar} de {total}")


if __name__ == "__main__":
    print("Objetivo do agente: conforto com mínimo gasto de energia\n")
    agente = AgenteObjetivos()
    # Dia simulado: esquenta de manhã, pico à tarde, esfria à noite
    for temperatura in [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]:
        agente.executar(temperatura)
    agente.avaliar_objetivo()
