from mapa_em_grafo import carrega_mapa_Lista
from algoritmo import dijkstra

G, origem, destino = carrega_mapa_Lista("maps/map_10x10.txt")

print(G.ordem())
print(origem,destino)
print(G.vizinhos(origem))
print(G.vizinhos(destino))

dist, prev = dijkstra( G, origem)

print(dist)
print(prev)

print(dist[destino])

#desenhar caminho
aux = destino
caminho = []
caminho.append(aux)
while aux != origem:
    aux = prev[aux]
    caminho.append(aux)

caminho.reverse()
print(caminho)




