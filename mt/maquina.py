from mt.fita import Fita

LIMITE_PADRAO = 1000

ACEITA = "ACEITA"
REJEITADA = "REJEITADA"
LIMITE = "LIMITE DE PASSOS"


class Passo:

    def __init__(self, numero, estado, fita, transicao):
        self.numero = numero
        self.estado = estado
        self.esquerda = fita.esquerda()
        self.simbolo = fita.ler()
        self.direita = fita.direita()
        self.transicao = transicao


class Resultado:

    def __init__(self, palavra, situacao, motivo, passos, fita_final):
        self.palavra = palavra
        self.situacao = situacao
        self.motivo = motivo
        self.passos = passos
        self.fita_final = fita_final


class MaquinaTuring:

    def __init__(self, definicao, LimitePassos=LIMITE_PADRAO):
        self.AlfabetoEntrada = definicao["alfabeto_entrada"]
        self.EstadoInicial = definicao["estado_inicial"]
        self.EstadosFinais = definicao["estados_finais"]
        self.delta = definicao["delta"]
        self.LimitePassos = LimitePassos

    def executar(self, palavra):
        fita = Fita(palavra)
        estado = self.EstadoInicial
        passos = [Passo(0, estado, fita, None)]

        for simbolo in palavra:
            if simbolo not in self.AlfabetoEntrada:
                return Resultado(palavra, REJEITADA,
                                 "o símbolo '" + simbolo + "' não pertence ao alfabeto de entrada",
                                 passos, fita.conteudo())

        numero = 0
        while True:
            if estado in self.EstadosFinais:
                return Resultado(palavra, ACEITA,
                                 "parada em estado final " + estado,
                                 passos, fita.conteudo())

            lido = fita.ler()
            chave = (estado, lido)

            if chave not in self.delta:
                return Resultado(palavra, REJEITADA,
                                 "travou: δ(" + estado + ", " + lido + ") indefinida",
                                 passos, fita.conteudo())

            if numero >= self.LimitePassos:
                return Resultado(palavra, LIMITE,
                                 "passou de " + str(self.LimitePassos) + " passos (possível loop infinito)",
                                 passos, fita.conteudo())

            proximo, escrito, direcao = self.delta[chave]
            fita.escrever(escrito)
            fita.mover(direcao)
            estado = proximo

            numero = numero + 1
            transicao = (chave[0], lido, proximo, escrito, direcao)
            passos.append(Passo(numero, estado, fita, transicao))
