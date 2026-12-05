
import json

# simbolo branco da fita
BRANCO = "_"

DIRECOES_VALIDAS = ["E", "D"]


class ErroDefinicao(Exception):
    pass


def carregar_json(caminho):
    # tenta abrir o arquivo e transformar em dicionario
    try:
        arquivo = open(caminho, "r", encoding="utf-8")
        dados = json.load(arquivo)
        arquivo.close()
    except FileNotFoundError:
        raise ErroDefinicao("arquivo não encontrado: " + caminho)
    except json.JSONDecodeError as e:
        raise ErroDefinicao("JSON inválido na linha " + str(e.lineno) + " (" + e.msg + ")")

    return dados


def pegar_lista(dados, campo):
    # funcao auxiliar: pega um campo que tem que ser lista de strings
    # se nao existir ou estiver errado ja da erro aqui
    if campo not in dados:
        raise ErroDefinicao("está faltando o campo '" + campo + "' no arquivo")

    lista = dados[campo]

    if type(lista) != list:
        raise ErroDefinicao("o campo '" + campo + "' tem que ser uma lista")

    for item in lista:
        if type(item) != str:
            raise ErroDefinicao("o campo '" + campo + "' só pode ter texto (strings)")

    return lista


def validar_definicao(dados):

    if type(dados) != dict:
        raise ErroDefinicao("o arquivo tem que ser um objeto JSON { ... }")

    estados = pegar_lista(dados, "estados")                    # Q
    alfabeto_entrada = pegar_lista(dados, "alfabeto_entrada")  # Sigma
    alfabeto_fita = pegar_lista(dados, "alfabeto_fita")        # Gama
    estados_finais = pegar_lista(dados, "estados_finais")      # F

    if "estado_inicial" not in dados:
        raise ErroDefinicao("está faltando o campo 'estado_inicial' no arquivo")
    estado_inicial = dados["estado_inicial"]                   # q0

    for simbolo in alfabeto_fita:
        if len(simbolo) != 1:
            raise ErroDefinicao("o símbolo '" + simbolo + "' da fita tem que ter só 1 caractere")

    if BRANCO not in alfabeto_fita:
        raise ErroDefinicao("o branco '_' tem que estar no alfabeto da fita")

    if BRANCO in alfabeto_entrada:
        raise ErroDefinicao("o branco '_' não pode estar no alfabeto de entrada")

    for simbolo in alfabeto_entrada:
        if simbolo not in alfabeto_fita:
            raise ErroDefinicao("o símbolo '" + simbolo + "' é de entrada mas não está no alfabeto da fita")

    if type(estado_inicial) != str:
        raise ErroDefinicao("o estado inicial tem que ser um texto, ex: \"q0\"")

    if estado_inicial not in estados:
        raise ErroDefinicao("o estado inicial '" + estado_inicial + "' não está na lista de estados")

    for estado in estados_finais:
        if estado not in estados:
            raise ErroDefinicao("o estado final '" + estado + "' não está na lista de estados")

    if "transicoes" not in dados:
        raise ErroDefinicao("está faltando o campo 'transicoes' no arquivo")

    transicoes = dados["transicoes"]

    if type(transicoes) != list:
        raise ErroDefinicao("o campo 'transicoes' tem que ser uma lista")

    delta = {}

    numero = 0
    for t in transicoes:
        numero = numero + 1   # so pra mostrar na mensagem de erro qual transicao ta errada

        if type(t) != list or len(t) != 5:
            raise ErroDefinicao("a transição " + str(numero) + " tem que ter 5 itens: "
                                "[estado, lido, proximo, escrito, direcao]")

        for item in t:
            if type(item) != str:
                raise ErroDefinicao("a transição " + str(numero) + " só pode ter texto")

        estado_atual = t[0]
        simbolo_lido = t[1]
        proximo_estado = t[2]
        simbolo_escrito = t[3]
        direcao = t[4].upper()   

        if estado_atual not in estados:
            raise ErroDefinicao("transição " + str(numero) + ": o estado '" + estado_atual + "' não existe")

        if proximo_estado not in estados:
            raise ErroDefinicao("transição " + str(numero) + ": o estado '" + proximo_estado + "' não existe")

        if simbolo_lido not in alfabeto_fita:
            raise ErroDefinicao("transição " + str(numero) + ": o símbolo '" + simbolo_lido + "' não está na fita")

        if simbolo_escrito not in alfabeto_fita:
            raise ErroDefinicao("transição " + str(numero) + ": o símbolo '" + simbolo_escrito + "' não está na fita")

        if direcao not in DIRECOES_VALIDAS:
            raise ErroDefinicao("transição " + str(numero) + ": a direção tem que ser E ou D, veio '" + t[4] + "'")

        chave = (estado_atual, simbolo_lido)

        if chave in delta:
            raise ErroDefinicao("transição " + str(numero) + ": já existe δ(" + estado_atual + ", "
                                + simbolo_lido + ") — a máquina tem que ser determinística")

        delta[chave] = (proximo_estado, simbolo_escrito, direcao)

    cadeias_teste = []
    if "cadeias_teste" in dados:
        cadeias_teste = pegar_lista(dados, "cadeias_teste")

    definicao = {}
    definicao["estados"] = estados
    definicao["alfabeto_entrada"] = alfabeto_entrada
    definicao["alfabeto_fita"] = alfabeto_fita
    definicao["estado_inicial"] = estado_inicial
    definicao["estados_finais"] = set(estados_finais)   
    definicao["delta"] = delta
    definicao["cadeias_teste"] = cadeias_teste

    return definicao


def ler_maquina(caminho):

    dados = carregar_json(caminho)
    definicao = validar_definicao(dados)
    return definicao
