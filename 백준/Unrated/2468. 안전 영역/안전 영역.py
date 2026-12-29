from collections import deque

N = int(input())
area = [list(map(int, input().split())) for __ in range(N)]

rain = {0}
for row in area:
    rain.update(row)


max_cnt = 0
for rh in rain:
    q = deque()
    visited = [[False] * N for __ in range(N)]
    cnt = 0

    for i in range(N):
        for j in range(N):

            if area[i][j] > rh and not visited[i][j]:
                cnt += 1
                q.append((i, j))
                visited[i][j] = True

                x = [0, 0, -1, 1]
                y = [-1, 1, 0, 0]

                while q:
                    current_y, current_x = q.popleft()
                    # print('current y, x: ', current_y, current_x)

                    for m in range(4):
                        my = current_y + y[m]
                        mx = current_x + x[m]
                        # print('my, mx: ', my, mx)

                        if 0 <= my < N and 0 <= mx < N and area[my][mx] > rh and not visited[my][mx]:
                            q.append((my, mx))
                            visited[my][mx] = True
                    # print('queue: ', q)
                    # print('------------------------')

    # print('cnt: ', cnt)
    # print('------------------------')
    # print('------------------------')
    # print('------------------------')
    max_cnt = max(max_cnt, cnt)
print(max_cnt)



