from collections import deque

def topo_sort(graph):
    indegree = {node: 0 for node in graph}
    for deps in graph.values():
        for d in deps:
            indegree[d] += 1
    queue = deque(n for n, d in indegree.items() if d == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for d in graph[node]:
            indegree[d] -= 1
            if indegree[d] == 0:
                queue.append(d)
    if len(order) != len(graph):
        raise ValueError("cycle detected")
    return order

tasks = {
    "shirt": ["tie", "belt"], "tie": ["jacket"], "pants": ["shoes", "belt"],
    "belt": ["jacket"], "socks": ["shoes"], "shoes": [], "jacket": [],
}
print(topo_sort(tasks))
