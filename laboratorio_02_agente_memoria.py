"""
Laboratório 02 — Agente com memória e histórico
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Evolução do Laboratório 01: o agente continua reativo, mas agora lembra.
Ele registra cada ciclo (temperatura, decisão, estado do ar), sabe a
temperatura anterior, detecta a tendência (subindo, descendo, estável) e
conta quantas vezes ligou e desligou o ar.

Executar:  python3 laboratorio_02_agente_memoria.py
"""


class AgenteTemperaturaMemoria:
    def __init__(self, limite_inferior=23, limite_superior=25):
        self.limite_inferior = limite_inferior
        self.limite_superior = limite_superior
        self.temperatura = None
        self.ar_ligado = False
        self.historico = []          # memória: lista de ciclos
        self.vezes_ligou = 0
        self.vezes_desligou = 0

    # Percepção do ambiente
    def perceber(self, temperatura):
        self.temperatura = temperatura

    # Memória: temperatura do ciclo anterior
    def temperatura_anterior(self):
        if not self.historico:
            return None
        return self.historico[-1]["temperatura"]

    # Memória: tendência a partir do histórico
    def tendencia(self):
        anterior = self.temperatura_anterior()
        if anterior is None:
            return "sem histórico"
        if self.temperatura > anterior:
            return "subindo"
        if self.temperatura < anterior:
            return "descendo"
        return "estável"

    # Regras de decisão (as mesmas do Laboratório 01)
    def decidir(self):
        if self.temperatura > self.limite_superior:
            return "LIGAR"
        if self.temperatura < self.limite_inferior:
            return "DESLIGAR"
        return "MANTER"

    # Execução da ação + registro na memória
    def agir(self, acao):
        # tendência calculada ANTES de registrar o ciclo atual,
        # comparando com a temperatura anterior guardada na memória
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
        print("Temperatura:", self.temperatura, "| Tendência:", tendencia)
        print("Decisão:", acao, "| Ar ligado:", self.ar_ligado)
        print("------------------")

    # Ciclo de funcionamento
    def executar(self, temperatura):
        self.perceber(temperatura)
        acao = self.decidir()
        self.agir(acao)
        return acao

    # O que o agente aprendeu da própria história
    def resumo(self):
        temperaturas = [c["temperatura"] for c in self.historico]
        print("=== Resumo da memória ===")
        print("Ciclos executados:", len(self.historico))
        print("Temperatura mínima:", min(temperaturas))
        print("Temperatura máxima:", max(temperaturas))
        print("Temperatura média:", round(sum(temperaturas) / len(temperaturas), 1))
        print("Vezes que ligou o ar:", self.vezes_ligou)
        print("Vezes que desligou o ar:", self.vezes_desligou)


if __name__ == "__main__":
    agente = AgenteTemperaturaMemoria()
    # Mesma sequência do Laboratório 01, para comparar
    for temperatura in [32, 28, 24, 22, 26]:
        agente.executar(temperatura)
    agente.resumo()
