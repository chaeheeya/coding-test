from collections import deque

N, K = map(int, input().split())

queue = deque()
queue.append((N, 0))
visited = [1e9] * 1000001
visited[N] = 0

while queue:
    current, time = queue.popleft()

    x = current
    y = time
    for r in [x-1, x+1, x*2]:
        if 0 <= r <= 100000 and visited[r] > y + 1:
            queue.append((r, y+1))
            visited[r] = y+1
            # print(r, visited[r], y + 1)

print(visited[K])