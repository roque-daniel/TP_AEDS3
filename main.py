from mapa_em_grafo import carrega_mapa_Lista
from algoritmo import dijkstra
from algoritmo import BellmanFord
import time

#lista com os mapas para rodar todos, apenas o nome, a pasta e o .txt ja estao no carregamento deles
mapas = ["map_10x10", "map_10x20", "map_20x10", "map_20x20", "map_50x30","map_50x50","map_100x50", "map_100x100", "map_300x100", "map_300x300"]

#funçao que recebe o grafo, origem e destino e o algoritmo desejado, e retorna o custo do menor caminho e a média do tempo medido, junto com a lista de predecessores.
def calculo_tempo_custo (G, origem, destino, algoritmo):
        tempos = []
        for i in range(10):  #roda 10 vezes, para gerar a media
            inicio = time.perf_counter()  #começa a mediçao do tempo apenas do algoritmo sem contar o carregamento do mapa
            try: #testa se vai estourar a memoria
                dist, prev = algoritmo(G,origem)
            except MemoryError:
                return "MEMORIA_LIMITE", "MEMORIA_LIMITE", None #retorna o que o custo e media deram erro de memoria e None para o prev
                              
            if dist == None and prev == None: #teste se excedeu o limite la no algoritmo e consulta aqui
                return "TEMPO_LIMITE", "TEMPO_LIMITE", None
            
            fim = time.perf_counter()
            tempo = fim - inicio
            tempos.append(tempo)

        custo = dist[destino]
        media = sum(tempos) / len(tempos)

        return custo, media, prev

#monta um caminho saindo do destino indo ate a origem. Retorna uma lista com esse caminho invertido, ou seja, da origem ao destino
def calcula_caminho(prev, origem,destino):
    aux = destino
    caminho = []
    caminho.append(aux)
    while aux != origem:
        aux = prev[aux]
        caminho.append(aux)

    caminho.reverse() #inversao do caminho, ja que montado de tras pra frente
    
    return caminho

#grava num arquivo uma copia do mapa, substituindo o caminho por asteriscos.
def desenha_caminho(mapa, caminho, colunas, origem, destino, arquivo_saida):
    copia = []
    for linha in mapa: #laço para transformar as strings de cada linha, em uma lista de caracteres
        copia.append(list(linha))
    for v in caminho:
        linha = v // colunas #formula de linha e coluna, inversa ao calculo das celulas
        coluna = v % colunas
        if v != origem and v != destino: #manter o I e o F, ja que inicio e fim
            copia[linha][coluna] = "*"
    with open(arquivo_saida, "w") as arq:
        for linha in copia:
            arq.write("".join(linha) + "\n") #escreve no arquivo, join junta os caracteres da lista em cada linha, voltando pra string, e \n para fazer separar as linhas 


#roda para todos os mapas da lista mapas.
for mapa in mapas:
    try: # teste para caso falte memoria em carregar o mapa, gerando o erro MEMORIA_LIMITE
        G, origem, destino, mapaGrade, colunas = carrega_mapa_Lista(mapa)
    except MemoryError:
        print("MEMORIA_LIMITE excedido com o mapa: ",mapa)
        continue

    print("Teste com: ",mapa)
    #para o Dijkstra, usando _D
    custo_D, media_D, prev_D = calculo_tempo_custo(G,origem,destino,dijkstra)
    if prev_D != None: # monta e desenha o caminho apenas se o algoritmo terminou, ou seja, nao estourou o TEMPO_LIMITE e MEMORIA_LIMITE
        caminho_D = calcula_caminho(prev_D, origem, destino)
        desenha_caminho(mapaGrade, caminho_D, colunas, origem, destino, f"saida_do_{mapa}_Dijkstra.txt")
    print("Custo do Dijkstra: ",custo_D)
    print("Tempo medio do Dijkstra: ",media_D)

    #para o BellmanFord, usando _B
    custo_B, media_B, prev_B = calculo_tempo_custo(G,origem,destino,BellmanFord)
    if prev_B != None: # monta e desenha o caminho apenas se o algoritmo terminou, ou seja, nao estourou o TEMPO_LIMITE e MEMORIA_LIMITE
        caminho_B = calcula_caminho(prev_B, origem, destino)
        desenha_caminho(mapaGrade, caminho_B, colunas, origem, destino, f"saida_do_{mapa}_BellmanFord.txt")
    print("Custo do BellmanFord: ",custo_B)
    print("Tempo medio do BellmanFord: ",media_B)
    print() #separar resultado apenas





#So pra testes

# print(G.ordem())
# print(origem,destino)
# print(G.vizinhos(origem))
# print(G.vizinhos(destino))

# #dijkstra
# dist_dijkstra, prev_dijkstra = dijkstra(G, origem)

# print(dist_dijkstra)
# print(prev_dijkstra)

# print(dist_dijkstra[destino])

# # desenhar caminho
# aux = destino
# caminho_dijkstra = []
# caminho_dijkstra.append(aux)
# while aux != origem:
#     aux = prev_dijkstra[aux]
#     caminho_dijkstra.append(aux)

# caminho_dijkstra.reverse()
# print(caminho_dijkstra)

#bellmanford
# dist_BellmanFord, prev_BellmanFord = BellmanFord(G, origem)
#
# print(dist_BellmanFord)
# print(prev_BellmanFord)
#
# print(dist_BellmanFord[destino])
#
# # desenhar caminho
# aux = destino
# caminho_BellmanFord = []
# caminho_BellmanFord.append(aux)
# while aux != origem:
#     aux = prev_BellmanFord[aux]
#     caminho_BellmanFord.append(aux)
#
# caminho_BellmanFord.reverse()
# print(caminho_BellmanFord)


