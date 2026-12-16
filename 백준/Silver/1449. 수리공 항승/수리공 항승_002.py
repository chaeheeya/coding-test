N, L = map(int, input().split())
pipe = list(map(int, input().split()))
pipe.sort()

cnt = 0
current = 0
for p in pipe:
    if p-0.5 >= current:
        cnt += 1
        current = p-0.5+L
    # print(f'{p}: {current}, {cnt}')
print(cnt)