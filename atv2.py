def josephus(n, k):
    sobrevivente = 0

    for i in range(2, n + 1):
        sobrevivente = (sobrevivente + k) % i

    return sobrevivente + 1

quantidadeCasos = int(input())

for caso in range(1, quantidadeCasos + 1):
    n, k = map(int, input().split())
    resposta = josephus(n, k)
    print(f"Caso {caso}: {resposta}")