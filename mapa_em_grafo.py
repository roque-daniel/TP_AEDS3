from estruturas_grafo import MatrizAdjacencias
from estruturas_grafo import ListaAdjacencias

def carrega_mapa_Lista(caminho_arquivo):

    mapa = []
    custo =  {'I' : 0, 'F' : 0, 'W' : 5, 'S' : 3, 'G' : 1}
    with open(caminho_arquivo) as arq:
        for linha in arq:
            mapa.append(linha.strip())
    
    linhas = len(mapa)
    colunas = len(mapa[0])

    G = ListaAdjacencias(linhas * colunas)

    for i in range(linhas):
        for j in range(colunas):
            celula = (i * colunas) + j
            char = mapa[i][j]

            if char == 'F':
                destino = celula
            if char == 'I':
                origem = celula    

            if j+1 < colunas:
                celula_direita = (i * colunas) + (j+1)
                if mapa[i][j+1] != "#":
                    G.addAresta(celula, celula_direita, custo[mapa[i][j+1]])
            
            if j-1 >= 0:
                celula_esquerda = (i * colunas) + (j-1)
                if mapa[i][j-1] != "#":
                    G.addAresta(celula, celula_esquerda, custo[mapa[i][j-1]])
            
            if i-1 >= 0 :
                celula_acima = ((i-1) * colunas) + j
                if mapa[i-1][j] != "#":
                    G.addAresta(celula, celula_acima, custo[mapa[i-1][j]])            
            
            if i+1 < linhas:
                celula_abaixo = ((i+1) * colunas) + j
                if mapa[i+1][j] != "#":
                    G.addAresta(celula, celula_abaixo, custo[mapa[i+1][j]])  


    
    return G, origem, destino