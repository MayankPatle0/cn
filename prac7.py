import heapq
 
def dijkstra(graph, src, n):
    dist = [float('inf')] * n
    visited = [False] * n
    dist[src] = 0
 
    pq = [(0, src)]  # (distance, vertex)
 
    while pq:
        d, u = heapq.heappop(pq)
 
        if visited[u]:
            continue
        visited[u] = True
 
        for v, weight in graph[u]:
            if not visited[v] and dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                heapq.heappush(pq, (dist[v], v))
 
    print("\nVertex\tDistance from Source")
    for i in range(n):
        d = dist[i] if dist[i] != float('inf') else "INF"
        print(f"{i}\t{d}")
 
    return dist
 
 
if __name__ == "__main__":
    n = int(input("Enter number of vertices: "))
    e = int(input("Enter number of edges: "))
 
    graph = [[] for _ in range(n)]
 
    print("Enter edges as: source destination weight")
    for _ in range(e):
        u, v, w = map(int, input().split())
        graph[u].append((v, w))
        graph[v].append((u, w))   # remove this line for a directed graph
 
    src = int(input("Enter source vertex: "))
 
    dijkstra(graph, src, n)
