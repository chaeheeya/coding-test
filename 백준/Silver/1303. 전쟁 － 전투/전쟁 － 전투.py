from collections import deque

N, M = map(int, input().split())
area = [list(input()) for __ in range(M)]

power = []
for idx, color in enumerate(['W', 'B']):
    q = deque()
    visited = [[False] * N for __ in range(M)]
    total = 0

    for i in range(M):
        for j in range(N):
            if area[i][j] == color and not visited[i][j]:
                q.append((i, j))
                visited[i][j] = True
                temp = 1

                while q:
                    current_y, current_x = q.popleft()

                    y = [-1, 1, 0, 0]
                    x = [0, 0, -1, 1]

                    for m in range(4):
                        my = current_y + y[m]
                        mx = current_x + x[m]

                        if 0 <= my < M and 0 <= mx < N and area[my][mx] == color and not visited[my][mx]:
                            q.append((my, mx))
                            visited[my][mx] = True
                            temp += 1

                total += (temp ** 2)
    power.append(total)

print(*power)

