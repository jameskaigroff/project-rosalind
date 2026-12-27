"""
Shortest Cycle Through a Given Edge
url: http://rosalind.info/problems/cte/

Given: A positive integer k≤20 and k simple directed graphs with positive integer edge weights and at most 103 vertices in the edge list format.
Return: For each graph, output the length of a shortest cycle going through the first specified edge if there is a cycle and "-1" otherwise.
"""

import numpy as np
import sys

# the input:
data = "../data/rosalind_cte.txt"
graphs = []
vertices = []
edges = []
first_specified_edges = []
with open(data, "r") as f:
    k = int(f.readline().strip())

    for line in f:
        # print(line)
        if len(line.strip().split(" "))==3:
            vertice1, vertice2, weight = list(map(int, line.strip().split(" ")))
            graph[vertice1][vertice2] = weight

        else:
            vertice, edge = map(int, line.strip().split(" "))
            graph = {v:{} for v in range(1, vertice+1)}
            graphs.append(graph)
            vertices.append(vertice)
            edges.append(edge)
            first_specified_edges.append(list(map(int, f.readline().strip().split(" "))))
# print(graphs)
# print(vertices)
# print(edges)
# print(first_specified_edges)


# the solution:
def BellmanFord(graph, vertice, source):
    # 初始化
    distance = {i:sys.maxsize for i in graph}
    predecessor = {i:None for i in graph}
    distance[source] = 0

    for i in range(vertice-1):
        for u in graph:
            if distance[u] != sys.maxsize:
                for v in graph[u]:
                    if distance[v] > distance[u] + graph[u][v]:
                        distance[v] = distance[u] + graph[u][v]
                        predecessor[v] = u
    
    for u in graph:
        if distance[u] != sys.maxsize:
            for v in graph[u]:
                if distance[v] > distance[u] + graph[u][v]:
                    print("with negative cycles")

    return distance, predecessor

# the results:
for n in range(k):
    graph = graphs[n]
    vertice = vertices[n]
    first_specified_edge = first_specified_edges[n]
    distance, predecessor = BellmanFord(graph, vertice, first_specified_edge[1])
    # print(distance)
    if distance[first_specified_edge[0]] == sys.maxsize:
        print(-1, end=" ")
    else:
        print(distance[first_specified_edge[0]]+first_specified_edge[2], end=" ")