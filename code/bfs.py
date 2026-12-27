"""
Breadth-First Search
url: http://rosalind.info/problems/bfs

Given: A simple directed graph with n≤103 vertices in the edge list format.
Return: An array D[1..n] where D[i] is the length of a shortest path from the vertex 1 to the vertex i (D[1]=0). If i is not reachable from 1 set D[i] to −1.
"""

# the input
data = "../data/rosalind_bfs.txt"
f = open(data, "r")
vertice, edge = map(int, f.readline().strip().split(" "))
graph = {i+1:[] for i in range(vertice)}
for line in f:
    l = list(map(int, line.strip().split(" ")))
    graph[l[0]].append(l[1])
f.close()

# the solution:
def BFS(start_vertice, vertice, graph):
    quene, order = [], []
    distance = {i+1:0 for i in range(vertice)} # shortest path
    quene.append(start_vertice)
    order.append(start_vertice)
    while quene:
        v = quene.pop(0)
        for n in graph[v]:
            if n not in order:
                distance[n] = distance[v] + 1
                order.append(n)
                quene.append(n)
    for k in distance.keys():
        if k not in order:
            distance[k] = -1
    return order, distance

start_vertice = 1
order, distance = BFS(start_vertice, vertice, graph)
for i in range(int(vertice)):
    print(distance[i+1], end = " ")