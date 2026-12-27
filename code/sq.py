"""
Square in a Graph
url: http://rosalind.info/problems/sq/

Given: A positive integer k≤20 and k simple undirected graphs with n≤400 vertices in the edge list format.
Return: For each graph, output "1" if it contains a simple cycle (that is, a cycle which doesn’t intersect itself) of length 4 and "-1" otherwise.
"""

import numpy as np

# the input
data = "../data/rosalind_sq.txt"
graphs = []
vertices = []
edges = []
with open(data, "r") as f:
    graph_count = int(f.readline().strip())

    for line in f:
        if line.strip():
            l = list(map(int, line.strip().split(" ")))
            graph[l[0]-1][l[1]-1] = 1
            graph[l[1]-1][l[0]-1] = 1

        else:
            vertice, edge = map(int, f.readline().strip().split(" "))
            graph = np.zeros((vertice, vertice), dtype=int)
            graphs.append(graph)
            vertices.append(vertice)
            edges.append(edge)
# print(graphs)
# print(vertices)
# print(edges)


# the solution
def DFS(graph, visited, n, vert, start, count):
    visited[vert] = True

    if n==0:
        visited[vert] = False
        if graph[vert][start] == 1:
            count += 1
            return count
        else:
            return count
    for i in range(v):
        if visited[i]==False and graph[vert][i]==1:
            count = DFS(graph, visited, n-1, i, start, count)
    visited[vert] = False
    return count


def countCycles(graph, n):
    visited = [False] * v

    count = 0
    for i in range(v-(n-1)):
        count = DFS(graph, visited, n-1, i, i, count)
        visited[i] = True
    return int(count/2)

for g in range(graph_count):
    # number of vertices 
    v = vertices[g]
    # length of cycles
    n = 4 
    # graph
    graph = graphs[g]

    if countCycles(graph, n) > 0:
        print(1, end=" ")
    else:
        print(-1, end=" ")