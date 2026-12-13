from estruturas_grafo import MatrizAdjacencias
from estruturas_grafo import ListaAdjacencias
import time

INF = float('inf')
TEMPO_LIMITE = 900

#algoritmo seguindo o pseudocodigo, recebendo o Grafo ja com suas propriedades e o vertice de Origem. Retornando listas com distancia e predecessores
def dijkstra(G, s):
   inicio = time.perf_counter() #contagem de tempo, para conferir se atinge o limite para os testes. Nao sendo do pseudocodigo, adicionado somente para mediçao.
   dist = []
   prev = []
   for v in range(G.ordem()): #carrega dist e prev em lista. Linha 1-3 pseudocodigo
        dist.append(INF)
        prev.append(None)
    
   #cria listas e conjuntos para o algoritmo. Linhas 4-7 do pseudocodigo  
   dist[s] = 0
   prev[s] = s
   O = set(range(G.ordem()))
   C = set()
   V = set(range(G.ordem())) #usado para a comparaçao C != V apenas. Nao no pseudocodigo
   while( C != V): #laço para percorrer todos os vertices. Linha 8 pseudocodigo
       if time.perf_counter() - inicio > TEMPO_LIMITE:
           return None, None #conferir no main essa saida para retornar que excedeu o limite
        
       menor = INF
       u = None
       for i in O: #laço para encontrar o menor dist. Linha 9 do pseudocodigo
           if dist[i] <= menor: # o <= serve para evitar erro com o infinito caso dist[i] seja inf, o u daria None se fosse apenas < 
               menor = dist[i]
               u = i
       # adicionar e remover o u dos conjuntos C e O. Linha 10-11 do pseudocodigo
       C.add(u)
       O.remove(u)
       for (v, peso) in (G.vizinhos(u)): #laço para preencher as distancias e predecessores dos vizinhos de u. Linha 12-15 do pseudocodigo
           if v in C: continue # conferencia se v ∉ C da linha 12
           if dist[v] > dist[u] + peso:
               dist[v] = dist[u] + peso
               prev[v] = u
   
   return dist,prev


def BellmanFord(G,s):
    inicio = time.perf_counter() #contagem de tempo, para conferir se atinge o limite para os testes. Nao sendo do pseudocodigo, adicionado somente para mediçao.
    dist = []
    prev = []
    for v in range(G.ordem()):
         dist.append(INF)
         prev.append(None)

    dist[s] = 0
    prev[s] = s
    for k in range(G.numVertices - 1):
        if time.perf_counter() - inicio > TEMPO_LIMITE:
            return None, None  #conferir no main essa saida para retornar que excedeu o limite
        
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