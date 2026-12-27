"""
Laboratório 05 — Agente com capacidade de comunicação
Pesquisa IA / Agentes Inteligentes — Roberto Dias

Evolução do Laboratório 04: o agente deixa de estar sozinho. Dois agentes
trocam mensagens estruturadas, no espírito das linguagens de comunicação
de agentes dos anos 1990 (KQML e FIPA-ACL, tema da dissertação de 1998
do autor): toda mensagem tem remetente, destinatário, ato comunicativo
(performatica), conteúdo e identificador da conversa.

Cenário: o Agente Sensor percebe a temperatura e informa; o Agente
Controlador, que tem o objetivo e a aprendizagem dos laboratórios
anteriores, decide e requisita a ação ao Agente Atuador, que executa
sobre o ar-condicionado e confirma.

  Sensor --INFORM(temperatura)--> Controlador
  Controlador --REQUEST(acao)--> Atuador
  Atuador --CONFIRM(estado)--> Controlador

Atos comunicativos usados: INFORM (informar um fato), REQUEST
(requisitar uma ação), CONFIRM (confirmar execução). É o vocabulário
mínimo de uma linguagem de comunicação entre agentes: a mensagem não é
texto solto, é um ato com intenção declarada, que o receptor interpreta
pelo ato, não adivinhando pelo conteúdo.

Executar:  python3 laboratorio_05_agente_comunicacao.py
"""

import itertools


# ----------------------------------------------------------------------
# A mensagem: estrutura mínima de uma linguagem de comunicação de agentes
# ----------------------------------------------------------------------
class Mensagem:
    _contador = itertools.count(1)

    def __init__(self, remetente, destinatario, performatica, conteudo, conversa=None):
        self.id = next(Mensagem._contador)
        self.remetente = remetente
        self.destinatario = destinatario
        self.performatica = performatica      # INFORM, REQUEST, CONFIRM
        self.conteudo = conteudo              # dicionário estruturado
        self.conversa = conversa or f"conv-{self.id}"

    def __str__(self):
        return (
            f"[{self.performatica}] {self.remetente} -> {self.destinatario} "
            f"| {self.conteudo} | conversa {self.conversa}"
        )


# ----------------------------------------------------------------------
# Canal de comunicação: entrega mensagens e mantém o registro da conversa
# ----------------------------------------------------------------------
class Canal:
    def __init__(self):
        self.agentes = {}
        self.registro = []

    def registrar(self, agente):
        self.agentes[agente.nome] = agente
        agente.canal = self

    def entregar(self, mensagem):
        self.registro.append(mensagem)
        print(" ", mensagem)
        destinatario = self.agentes[mensagem.destinatario]
        return destinatario.receber(mensagem)


class Agente:
    def __init__(self, nome):
        self.nome = nome
        self.canal = None

    def enviar(self, destinatario, performatica, conteudo, conversa=None):
        mensagem = Mensagem(self.nome, destinatario, performatica, conteudo, conversa)
        return self.canal.entregar(mensagem)

    def receber(self, mensagem):
        raise NotImplementedError


# ----------------------------------------------------------------------
# Agente Sensor: só percebe o ambiente e informa. Não decide nada.
# ----------------------------------------------------------------------
class AgenteSensor(Agente):
    def __init__(self):
        super().__init__("sensor")

    def perceber_e_informar(self, temperatura):
        return self.enviar(
            "controlador", "INFORM", {"temperatura": temperatura}
        )

    def receber(self, mensagem):
        return None


# ----------------------------------------------------------------------
# Agente Atuador: só executa ações sobre o ar-condicionado e confirma.
# ----------------------------------------------------------------------
class AgenteAtuador(Agente):
    def __init__(self):
        super().__init__("atuador")
        self.ar_ligado = False

    def receber(self, mensagem):
        if mensagem.performatica != "REQUEST":
            return None
        acao = mensagem.conteudo["acao"]
        if acao == "LIGAR":
            self.ar_ligado = True
        elif acao in ("DESLIGAR", "AGUARDAR"):
            self.ar_ligado = False
        return self.enviar(
            mensagem.remetente,
            "CONFIRM",
            {"acao_executada": acao, "ar_ligado": self.ar_ligado},
            conversa=mensagem.conversa,
        )


# ----------------------------------------------------------------------
# Agente Controlador: o cérebro. Objetivo + aprendizagem (Laboratórios
# 03 e 04), mas agora ele não percebe nem age diretamente: recebe
# INFORM do sensor e envia REQUEST ao atuador.
# ----------------------------------------------------------------------
class AgenteControlador(Agente):
    def __init__(self, faixa=(23, 25), taxa_aprendizagem=0.5, ciclos_por_dia=12):
        super().__init__("controlador")
        self.faixa_min, self.faixa_max = faixa
        self.objetivo = (
            f"manter a temperatura entre {self.faixa_min} e "
            f"{self.faixa_max} °C gastando o mínimo de energia"
        )
        self.taxa = taxa_aprendizagem
        self.variacao_por_horario = [0.0] * ciclos_por_dia
        self.previsao_anterior = None
        self.horario_anterior = None
        self.ar_ligado = False
        self.ciclo = 0
        self.ciclos_com_ar = 0
        self.erros = []

    @property
    def horario(self):
        return self.ciclo % len(self.variacao_por_horario)

    def aprender(self, temperatura):
        if self.previsao_anterior is None:
            return
        erro = temperatura - self.previsao_anterior
        self.erros.append(abs(erro))
        self.variacao_por_horario[self.horario_anterior] += self.taxa * erro

    def prever(self, temperatura, ciclos=1):
        n = len(self.variacao_por_horario)
        total = temperatura
        for i in range(ciclos):
            total += self.variacao_por_horario[(self.horario + i) % n]
        return round(total, 1)

    def decidir(self, temperatura):
        previsao = self.prever(temperatura)
        if temperatura > self.faixa_max:
            if self.prever(temperatura, ciclos=2) <= self.faixa_max:
                return "AGUARDAR"
            return "LIGAR"
        if temperatura < self.faixa_min:
            return "DESLIGAR"
        if previsao > self.faixa_max and not self.ar_ligado:
            return "LIGAR"
        return "MANTER"

    def receber(self, mensagem):
        if mensagem.performatica == "INFORM":
            temperatura = mensagem.conteudo["temperatura"]
            self.aprender(temperatura)
            acao = self.decidir(temperatura)
            self.previsao_anterior = self.prever(temperatura)
            self.horario_anterior = self.horario
            self.ciclo += 1
            print(f"  [controlador decide: {acao}]")
            return self.enviar(
                "atuador", "REQUEST", {"acao": acao}, conversa=mensagem.conversa
            )
        if mensagem.performatica == "CONFIRM":
            self.ar_ligado = mensagem.conteudo["ar_ligado"]
            if self.ar_ligado:
                self.ciclos_com_ar += 1
            return None
        return None


if __name__ == "__main__":
    canal = Canal()
    sensor = AgenteSensor()
    controlador = AgenteControlador()
    atuador = AgenteAtuador()
    for agente in (sensor, controlador, atuador):
        canal.registrar(agente)

    dia = [23, 24, 26, 28, 30, 29, 27, 26, 25, 24, 22, 21]

    for rodada in range(1, 4):
        print(f"\n########## Rodada {rodada}: o mesmo dia, três agentes conversando ##########")
        controlador.ciclo = 0
        controlador.ciclos_com_ar = 0
        controlador.erros = []
        controlador.previsao_anterior = None
        controlador.horario_anterior = None
        controlador.ar_ligado = False
        atuador.ar_ligado = False
        for temperatura in dia:
            sensor.perceber_e_informar(temperatura)
        erro_medio = round(sum(controlador.erros) / len(controlador.erros), 2)
        print(f"\nRodada {rodada}: gasto {controlador.ciclos_com_ar} de 12 ciclos, "
              f"erro médio de previsão {erro_medio} °C")

    print(f"\nTotal de mensagens trocadas: {len(canal.registro)}")
    print("Atos comunicativos usados:",
          sorted({m.performatica for m in canal.registro}))
