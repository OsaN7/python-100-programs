graph = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}

def components(graph):
    seen, groups = set(), []
    for start in graph:
        if start in seen:
            continue
        stack, group = [start], []
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            group.append(node)
            stack.extend(graph[node])
        groups.append(sorted(group))
    return groups

print(components(graph))
