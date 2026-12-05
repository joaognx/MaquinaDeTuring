BRANCO = "_"


class Fita:

    def __init__(self, palavra):
        self.celulas = list(palavra) + [BRANCO]
        self.cabeca = 0

    def ler(self):
        return self.celulas[self.cabeca]

    def escrever(self, simbolo):
        self.celulas[self.cabeca] = simbolo

    def mover(self, direcao):
        if direcao == "D":
            self.cabeca = self.cabeca + 1
            if self.cabeca == len(self.celulas):
                self.celulas.append(BRANCO)

        elif direcao == "E":
            if self.cabeca == 0:
                self.celulas.insert(0, BRANCO)
            else:
                self.cabeca = self.cabeca - 1

        else:
            raise ValueError("direção inválida: " + str(direcao))

    def esquerda(self):
        return "".join(self.celulas[:self.cabeca])

    def direita(self):
        return "".join(self.celulas[self.cabeca + 1:])

    def conteudo(self):
        return "".join(self.celulas)
