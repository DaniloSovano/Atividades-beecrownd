def entrada():
    numCasos = int(input())
    dados = {}

    for caso in range(1, numCasos + 1):
        qtdEquipes, qtdPartidas = map(int, input().split())

        equipes = []
        for i in range(qtdEquipes):
            equipes.append(input().strip())

        partidas = []
        for i in range(qtdPartidas):
            partidas.append(input().strip())

        dados[f"equipes{caso}"] = equipes
        dados[f"partidas{caso}"] = partidas

    return dados, numCasos


def criterio(time, tabela):
    pontos = tabela[time]["pontos"]
    vitorias = tabela[time]["vitorias"]
    gols = tabela[time]["gols"]
    ordem = tabela[time]["ordem"]

    return [pontos, vitorias, gols, -ordem]


def merge(esquerda, direita, tabela):
    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        if criterio(esquerda[i], tabela) >= criterio(direita[j], tabela):
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    while i < len(esquerda):
        resultado.append(esquerda[i])
        i += 1

    while j < len(direita):
        resultado.append(direita[j])
        j += 1

    return resultado


def mergeSort(classificacao, tabela):
    if len(classificacao) <= 1:
        return classificacao

    meio = len(classificacao) // 2
    esquerda = mergeSort(classificacao[:meio], tabela)
    direita = mergeSort(classificacao[meio:], tabela)

    return merge(esquerda, direita, tabela)


def ordenarClassificacao(equipes, tabela):
    return mergeSort(equipes[:], tabela)


def tratarDados(dados, numCasos):
    for i in range(1, numCasos + 1):
        equipes = dados[f"equipes{i}"]
        partidas = dados[f"partidas{i}"]

        tabela = {}

        for posicao, equipe in enumerate(equipes):
            tabela[equipe] = {
                "pontos": 0,
                "vitorias": 0,
                "gols": 0,
                "ordem": posicao
            }

        for partida in partidas:
            jogo = partida.split()

            golsA = int(jogo[0])
            timeA = jogo[1]
            golsB = int(jogo[2])
            timeB = jogo[3]

            tabela[timeA]["gols"] += golsA
            tabela[timeB]["gols"] += golsB

            if golsA > golsB:
                tabela[timeA]["pontos"] += 3
                tabela[timeA]["vitorias"] += 1
            elif golsB > golsA:
                tabela[timeB]["pontos"] += 3
                tabela[timeB]["vitorias"] += 1
            else:
                tabela[timeA]["pontos"] += 1
                tabela[timeB]["pontos"] += 1

        classificacao = ordenarClassificacao(equipes, tabela)

        for equipe in classificacao:
            print(equipe)


dados, numCasos = entrada()
tratarDados(dados, numCasos)