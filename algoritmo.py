from estruturas_grafo import MatrizAdjacencias
from estruturas_grafo import ListaAdjacencias
import time

INF = float('inf')
TEMPO_LIMITE = 900

def dijkstra(G, s):
   inicio = time.perf_counter()
   dist = []
   prev = []
   for v in range(G.ordem()):
        dist.append(INF)
        prev.append(None)
    

   dist[s] = 0
   prev[s] = s
   O = list(range(G.ordem()))
   C = []
   
   while( len(C) != G.ordem()):
       if time.perf_counter() - inicio > TEMPO_LIMITE:
           return None, None
        
       menor = INF
       u = None
       for i in O:
           if dist[i] < menor:
               menor = dist[i]
               u = i
       if u == None: break

       C.append(u)
       O.remove(u)
       for (v, peso) in (G.vizinhos(u)):
           if v in C: continue
           if dist[v] > dist[u] + peso:
               dist[v] = dist[u] + peso
               prev[v] = u
   
   return dist,prev


def BellmanFord(G,s):
    inicio = time.perf_counter()
    dist = []
    prev = []
    for v in range(G.ordem()):
         dist.append(INF)
         prev.append(None)

    dist[s] = 0
    prev[s] = s
    for k in range(G.numVertices - 1):
        if time.perf_counter() - inicio > TEMPO_LIMITE:
            return None, None
        
        atualizou = False
        for u in range(G.ordem()):
             for (v, peso) in (G.vizinhos(u)):
                 if dist[v] > dist[u] + peso:
                     dist[v] = dist[u] + peso
                     prev[v] = u
                     atualizou = True

        if atualizou == False:
            break    

    return dist, prev