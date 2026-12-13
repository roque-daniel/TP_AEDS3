from mapa_em_grafo import carrega_mapa_Lista
from algoritmo import dijkstra
from algoritmo import BellmanFord
import time

mapas = ["maps/map_10x10.txt", "maps/map_10x20.txt", "maps/map_20x10.txt", "maps/map_20x20.txt", "maps/map_50x30.txt","maps/map_50x50.txt","maps/map_100x50.txt", "maps/map_100x100.txt", "maps/map_300x100.txt", "maps/map_300x300.txt"]


def calculo_tempo_custo (G, origem, destino, algoritmo):
        tempos = []
        for i in range(10):
            inicio = time.perf_counter()
            try:
                dist, prev = algoritmo(G,origem)
            except MemoryError:
                return "MEMORIA_LIMITE", "MEMORIA_LIMITE"
                              
            if dist == None and prev == None:
                return "TEMPO_LIMITE", "TEMPO_LIMITE"
            
            fim = time.perf_counter()
            tempo = fim - inicio
            tempos.append(tempo)

        custo = dist[destino]
        media = sum(tempos) / len(tempos)

        return custo, media

for mapa in mapas:
    try:
        G, origem, destino = carrega_mapa_Lista(mapa)
    except MemoryError:
        print("MEMORIA_LIMITE excedido com o mapa: ",mapa)
        continue



    print("Teste com: ",mapa)
    custo_D, media_D = calculo_tempo_custo(G,origem,destino,dijkstra)
    print("Custo do Dijsktra: ",custo_D)
    print("Tempo medio do Dijsktra: ",media_D)

    custo_B, media_B = calculo_tempo_custo(G,origem,destino,BellmanFord)
    print("Custo do BellmanFord: ",custo_B)
    print("Tempo medio do BellmanFord: ",media_B)
    print()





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


