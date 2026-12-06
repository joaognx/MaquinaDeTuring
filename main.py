
import argparse

from mt.leitor import ler_maquina, ErroDefinicao
from mt.maquina import MaquinaTuring
from mt.exibicao import exibir_resultado, exibir_resumo


def main():
    parser = argparse.ArgumentParser(description="Simulador de Máquina de Turing")
    parser.add_argument("arquivo", help="Arquivo JSON da máquina")
    parser.add_argument("-p",dest="palavras",action="append",help="Palavra para testar")
    parser.add_argument("--rastreio",action="store_true",help="Mostra as transições utilizadas")

    args = parser.parse_args()

    try:
        definicao = ler_maquina(args.arquivo)
        maquina = MaquinaTuring(definicao)
        palavras = args.palavras if args.palavras else definicao["cadeias_teste"]
        resultados = []

        for palavra in palavras:
            resultado = maquina.executar(palavra)
            exibir_resultado(resultado, args.rastreio)
            resultados.append(resultado)

        exibir_resumo(resultados)

    except ErroDefinicao as erro:
        print("Erro na definição:", erro)


if __name__ == "__main__":
    main()
