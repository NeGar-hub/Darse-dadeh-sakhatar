def bfs(graph,start):
    visited = set()
    queue = inst-queue([start])
    visited.add(start)
    tr_ordwr = []
    while queue:
        vertex = queue.pop()
        tr_order.append(vertex)
        for ne in graph [vertex]
            if ne not in visited :
                visited.append(ne)
                queue.append(ne)
    return tr_order