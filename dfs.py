def dfs(start, graph):
    stack = [start]
    visited = set()
    
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)

        for nei in graph[node]:
            if nei not in visited:
                stack.append(nei)

    return visited
