graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": ["F"], "E": ["F"], "F": []}

def dfs(node, seen=None):
    seen = seen if seen is not None else []
    seen.append(node)
    for neighbour in graph[node]:
        if neighbour not in seen:
            dfs(neighbour, seen)
    return seen

print(dfs("A"))
