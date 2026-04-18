""" Código desenvolvido como resolução do desafio beecrowd | 1588
Desenvolvido por: Danilo Sovano, Leonardo Freire
"""

def entrada(texto):
    linhas = texto.splitlines()
    indice = 0

    numCasos = int(linhas[indice])
    indice += 1

    dados = {}

    for caso in range(1, numCasos + 1):
        qtdEquipes, qtdPartidas = map(int, linhas[indice].split())
        indice += 1

        equipes = []
        for i in range(qtdEquipes):
            equipes.append(linhas[indice].strip())
            indice += 1

        partidas = []
        for i in range(qtdPartidas):
            partidas.append(linhas[indice].strip())
            indice += 1

        dados[f"equipes{caso}"] = equipes
        dados[f"partidas{caso}"] = partidas

    return dados, numCasos


def criterio(time, tabela):
    pontos = tabela[time]["pontos"]
    vitorias = tabela[time]["vitorias"]
    gols = tabela[time]["gols"]
    ordem = tabela[time]["ordem"]

    return [pontos, vitorias, gols, -ordem]


def ordenarClassificacao(equipes, tabela):
    classificacao = equipes[:]

    for i in range(len(classificacao)):
        for j in range(len(classificacao) - 1 - i):
            if criterio(classificacao[j], tabela) < criterio(classificacao[j + 1], tabela):
                classificacao[j], classificacao[j + 1] = classificacao[j + 1], classificacao[j]

    return classificacao


def tratarDados(dados, numCasos):
    resultadoFinal = []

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
            resultadoFinal.append(equipe)

    return resultadoFinal


texto = """3
2 2
palmeiras
santos
1 palmeiras 2 santos
2 palmeiras 0 santos
2 2
b
a
1 a 1 b
1 b 1 a
4 7
b
a
c
d
2 a 1 b
1 b 1 a
2 c 3 a
4 b 2 d
0 b 1 c
1 b 0 c
7 d 1 b"""

dados, numCasos = entrada(texto)
resultado = tratarDados(dados, numCasos)

for equipe in resultado:
    print(equipe)