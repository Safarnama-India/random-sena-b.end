import heapq

def shortest_path(graph, start, end):
    queue = [(0, start, [])]
    visited = set()

    while queue:
        (cost, node, path) = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        path = path + [node]

        if node == end:
            return {"path": path, "distance": cost}

        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(
                    queue,
                    (cost + graph[node][neighbor], neighbor, path)
                )

    return {"path": [], "distance": -1}