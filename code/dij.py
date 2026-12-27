"""
Dijkstra's Algorithm
url: http://rosalind.info/problems/dij/

Given: A simple directed graph with positive edge weights from 1 to 103 and n≤103 vertices in the edge list format.
Return: An array D[1..n] where D[i] is the length of a shortest path from the vertex 1 to the vertex i (D[1]=0). If i is not reachable from 1 set D[i] to −1.
"""

import numpy as np
import sys

# the input
data = "../data/rosalind_dij.txt"

with open(data, "r") as f:
    vertice, edge = map(int, f.readline().strip().split(" "))
    # graph = np.zeros((vertice, vertice), dtype=int)
    graph = [[sys.maxsize] *vertice for i in range(vertice)]
    for line in f:
        node1, node2, weight = map(int, line.strip().split(" "))
        graph[node1-1][node2-1] = weight
        # graph[node2-1][node1-1] = weight
# print(graph)

# the solution
def minDistance(dist, visited):
    mini = sys.maxsize
    mini_index = dist.index(mini)

    for v in range(vertice):
        if dist[v] < mini and visited[v] == False:
            mini = dist[v]
            mini_index = v
    return mini_index

def dijkstra(src, graph, vertice):
    dist = [sys.maxsize] * vertice
    dist[src] = 0
    visited = [False] * vertice

    for c in range(vertice):
        u = minDistance(dist, visited)
        visited[u] = True

        for v in range(vertice):
            if graph[u][v]>0 and visited[v]==False and dist[v] > dist[u]+graph[u][v]:
                dist[v] = dist[u] + graph[u][v]

    for n in range(vertice):
        # print(n, '\t', dist[n])

        if dist[n] < sys.maxsize:
            print(dist[n], end=" ")
        else:
            print(-1, end=" ")

dijkstra(0, graph, vertice)
# print(sys.maxsize)