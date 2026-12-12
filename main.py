from mapa_em_grafo import carrega_mapa_Lista
from algoritmo import dijkstra
from algoritmo import BellmanFord

G, origem, destino = carrega_mapa_Lista("maps/map_10x10.txt")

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


