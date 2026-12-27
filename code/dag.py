"""
Testing Acyclicity
url: http://rosalind.info/problems/dag/

Given: A positive integer k≤20 and k simple directed graphs in the edge list format with at most 103 vertices and 3⋅103 edges each.
Return: For each graph, output "1" if the graph is acyclic and "-1" otherwise.
"""

# the input
data = "../data/rosalind_dag.txt"
graphs = []
vertices = []
edges = []
with open(data, "r") as f:
    graph_count = int(f.readline().strip())

    for line in f:
        if line.strip():
            l = list(map(int, line.strip().split(" ")))
            graph[l[0]].append(l[1])

        else:
            vertice, edge = map(int, f.readline().strip().split(" "))
            graph = {i+1:[] for i in range(vertice)}
            graphs.append(graph)
            vertices.append(vertice)
            edges.append(edge)
# print(graphs)
# print(vertices)
# print(edges)

# the solution:
def dfs(order, graph, v, visited):
    # print(graph, v, visited)
    if visited[v]:
        order.append(v)
        return True
    visited[v] = True
    order.append(v)

    for i in graph[v]:
        return(dfs(order, graph, i, visited))
    return False

def isDAG(graph, vertice):
    for v in range(1, vertice+1):
        visited = [False for i in range(int(vertice)+1)]
        order = []

        if dfs(order, graph, v, visited):
            # print(order)
            # for o in order:
            #     print(o, graph[o])
            return(-1)

    return(1)

for n in range(len(graphs)):
    graph = graphs[n]
    vertice = vertices[n]
    print(isDAG(graph, vertice), end=" ")