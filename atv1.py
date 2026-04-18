""" Código desenvolvido como resolução do desafio beecrowd | 1588
Desenvolvido por: Danilo Sovano, Leonardo Freire
"""


def entrada(texto):
    linhas = texto.splitlines()
    indice = 0

    numCasos = int(linhas[indice])
    indice += 1

    for caso in range(numCasos):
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

        print("Caso", caso + 1)
        print("Equipes:", equipes)
        print("Partidas:", partidas)
        print("Próximo caso começa na linha:", indice)

entrada("""3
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
7 d 1 b""")