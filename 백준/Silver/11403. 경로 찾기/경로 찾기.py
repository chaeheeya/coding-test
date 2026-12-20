from collections import deque

N = int(input())
graph = []
for __ in range(N):
    graph.append(list(map(int, input().split())))


for node in range(N):
    visited = [0] * N
    q = deque()
    q.append(node)

    while q:
        current = q.popleft()
        for idx, n in enumerate(graph[current]):
            if n == 1 and visited[idx] == 0:
                q.append(idx)
                visited[idx] = 1

    print(*visited)
