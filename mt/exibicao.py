
def formatar_ci(passo):
    esquerda = passo.esquerda
    estado = passo.estado
    simbolo = passo.simbolo
    direita = passo.direita

    return f"{esquerda} ({estado}, {simbolo}) {direita}".strip()


def formatar_transicao(t):
    estado, lido, proximo, escrito, direcao = t
    return f"δ({estado}, {lido}) = ({proximo}, {escrito}, {direcao})"

def nome_palavra(palavra):
    return palavra if palavra else "ε"

def exibir_resultado(res, rastreio=False):
    print(f"{nome_palavra(res.palavra):<15} {res.situacao:<20} {len(res.passos) - 1}")

    for passo in res.passos:
        print(f"Passo {passo.numero} : {formatar_ci(passo)}")

        if rastreio and passo.transicao is not None:
            print(" " + formatar_transicao(passo.transicao))

    print(f"\nResultado: {res.situacao} ({res.motivo})")
    print("Fita final:", res.fita_final)


def exibir_resumo(lista):
    print("\nRESUMO")
    print(f"{'Palavra':<15} {'Resultado':<20} {'Passos'}")

    for res in lista:
        print(f"{res.palavra:<15} {res.situacao:<20} {len(res.passos) - 1}")
