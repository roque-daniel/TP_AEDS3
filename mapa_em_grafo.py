from estruturas_grafo import MatrizAdjacencias
from estruturas_grafo import ListaAdjacencias


#funçao que cria uma matriz do mapa
def carrega_mapa(mapa,encoding="utf-8"):

   matriz = []

   with open(mapa,'r',encoding=encoding) as arquivo:
    for linha in arquivo:
            linha_sem_quebra = linha.rstrip("\r\n")
            caracteres = list(linha_sem_quebra)
            matriz.append(caracteres)

    return matriz
#funçao que busca o vizinho de cada verice no mapa

def vizinhos_matriz(matriz, l, c):
    n_linhas = len(matriz)
    n_colunas = len(matriz[0]) if n_linhas > 0 else 0
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # cima, baixo, esquerda, direita
    vizinhos = []

    for dr, dc in direcoes:
        nl = l + dr
        nc = c + dc

        if 0 <= nl < n_linhas and 0 <= nc < n_colunas:
            valor = matriz[nl][nc]
            if valor == "#":
                continue
            vizinhos.append(((nl, nc), valor))

    return vizinhos
 

def criagrafo(matriz):
    n_linhas = len(matriz)
    n_colunas = len(matriz[0]) if n_linhas > 0 else 0
    G = MatrizAdjacencias((n_linhas) * (n_colunas))

    for l in range(n_linhas):
        for c in range(n_colunas):
            if matriz[l][c] == "#":
                continue

            u = l * n_colunas + c
            vizinhos = vizinhos_matriz(matriz, l, c)

            for (nl, nc), valor in vizinhos:
              

            

                G.addAresta(u, v, peso)

    return G