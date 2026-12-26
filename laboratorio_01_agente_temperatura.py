"""
Laboratório 01 — Agente de controle de temperatura
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Agente reativo simples em Python puro, sem bibliotecas.
Ciclo: perceber -> decidir -> agir.
Faixa de conforto: 23 °C a 25 °C.
Acima de 25: LIGAR o ar. Abaixo de 23: DESLIGAR. Na faixa: MANTER.

Executar:  python3 laboratorio_01_agente_temperatura.py
"""


class AgenteTemperatura:
    def __init__(self):
        self.temperatura = 0
        self.ar_ligado = False

    # Percepção do ambiente
    def perceber(self, temperatura):
        self.temperatura = temperatura

    # Regras de decisão
    def decidir(self):
        if self.temperatura > 25:
            return "LIGAR"
        elif self.temperatura < 23:
            return "DESLIGAR"
        else:
            return "MANTER"

    # Execução da ação
    def agir(self, acao):
        if acao == "LIGAR":
            self.ar_ligado = True
        elif acao == "DESLIGAR":
            self.ar_ligado = False
        print("Temperatura:", self.temperatura)
        print("Decisão:", acao)
        print("Ar ligado:", self.ar_ligado)
        print("------------------")

    # Ciclo de funcionamento
    def executar(self, temperatura):
        self.perceber(temperatura)
        acao = self.decidir()
        self.agir(acao)


if __name__ == "__main__":
    agente = AgenteTemperatura()
    for temperatura in [32, 28, 24, 22, 26]:
        agente.executar(temperatura)
