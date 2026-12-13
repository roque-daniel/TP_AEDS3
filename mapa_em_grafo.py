from estruturas_grafo import MatrizAdjacencias
from estruturas_grafo import ListaAdjacencias

#função pega um mapa pelo nome do txt e transforma ele pro grafo, em Lista de Adjacencias. Vai retornar o grafo , origem, destino, a lista de string(mapa) e numero de Colunas
def carrega_mapa_Lista(nomeArquivo):

    mapa = []
    #dicionario para salvar os custos de cada caracter do mapa, o inicio e final nao tem custo pra chegar. # nao esta aqui, ja testado na hora de addAresta
    custo =  {'I' : 0, 'F' : 0, 'W' : 5, 'S' : 3, 'G' : 1}
    with open(f"maps/{nomeArquivo}.txt") as arq:
        for linha in arq:
            mapa.append(linha.strip())  #add a linha tirando o \n que tem no final, fica uma lista de strings
    
    linhas = len(mapa)
    colunas = len(mapa[0])

    G = ListaAdjacencias(linhas * colunas) #tamanho numero de vertices, mapa retangular linhas vezes colunas

    for i in range(linhas):
        for j in range(colunas):
            celula = (i * colunas) + j  #define o numero do vertice de cada caracter do mapa, na formula o i*colunas serve para "somar" a contagem com o que ja tinha na outra linha
            char = mapa[i][j]

            if char == 'F':
                destino = celula
            if char == 'I':
                origem = celula    

            #testes para conferir se existe os vizinho da direita,esquerda, em cima, embaixo, se houver ele adiciona aresta, caso nao seja é #(obstaculo intransponivel).
            if j+1 < colunas: # testa se é a ultima coluna
                celula_direita = (i * colunas) + (j+1)
                if mapa[i][j+1] != "#":
                    G.addAresta(celula, celula_direita, custo[mapa[i][j+1]])  #o peso vai ser o custo de entrar no vizinho
            
            if j-1 >= 0: #testa se é a primeira coluna
                celula_esquerda = (i * colunas) + (j-1)
                if mapa[i][j-1] != "#":
                    G.addAresta(celula, celula_esquerda, custo[mapa[i][j-1]])
            
            if i-1 >= 0 : #testa se é a primeira linha, a mais em cima
                celula_acima = ((i-1) * colunas) + j
                if mapa[i-1][j] != "#":
                    G.addAresta(celula, celula_acima, custo[mapa[i-1][j]])            
            
            if i+1 < linhas: #testa se é a ultima linha, a mais embaixo
                celula_abaixo = ((i+1) * colunas) + j
                if mapa[i+1][j] != "#":
                    G.addAresta(celula, celula_abaixo, custo[mapa[i+1][j]])  


    
    return G, origem, destino, mapa, colunas