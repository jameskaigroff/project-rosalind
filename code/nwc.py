"""
Negative Weight Cycle
url: http://rosalind.info/problems/nwc/

Given: A positive integer k≤20 and k simple directed graphs with integer edge weights from −103 to 103 and n≤103 vertices in the edge list format.
Return: For each graph, output "1" if it contains a negative weight cycle and "-1" otherwise.
"""

import sys

# the input:
data = "../data/rosalind_nwc.txt"
graphs = []
vertices = []
edges = []
negative_vertices=[]

with open(data, "r") as f:
    k = int(f.readline().strip())
    for line in f:
        if len(line.strip().split(" "))==3:
            vertice1, vertice2, weight = map(int, line.strip().split(" "))
            graph[vertice1][vertice2] = weight
            if weight < 0:
                negative_vertice.append(vertice1)

        else:
            vertice, edge = map(int, line.strip().split(" "))
            graph = {v:{} for v in range(1, vertice+1)}
            graphs.append(graph)
            vertices.append(vertice)
            edges.append(edge)
            negative_vertice = []
            negative_vertices.append(negative_vertice)
# print(graphs)


# the solustion:
def BellmanFord(graph, vertice, source):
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
                    return distance, True

    return distance, False

# the results:
for i in range(k):
    graph = graphs[i]
    vertice = vertices[i]
    negative_vertice = negative_vertices[i]
    flag = False
    for ve in negative_vertice:
        distance, b = BellmanFord(graph, vertice, ve)
        if b:
            print(1, end=" ")
            flag=True
            break
    if not flag:
            print(-1, end=" ")