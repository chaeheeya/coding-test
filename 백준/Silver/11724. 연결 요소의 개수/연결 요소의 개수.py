from collections import deque

N, M = map(int, input().split())
graph = [[] for __ in range(N+1)]
for __ in range(M):
    i, j = map(int, input().split())
    graph[i].append(j)
    graph[j].append(i)

visited = [False] * (N+1)
q = deque()
answer = 0

for node in range(1, N+1):
    if not visited[node]:
        q.append(node)
        visited[node] = True
        
        answer += 1

        while q:
            current = q.popleft()

            for i in graph[current]:
                if not visited[i]:
                    q.append(i)
                    visited[i] = True
print(answer)