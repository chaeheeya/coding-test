'''
문제 분석
- 구해야 하는 것: 테이프의 최소 개수
'''
from collections import deque


N, L = map(int, input().split(' '))
holes = list(map(int, input().split(' ')))
holes.sort()
holes = deque(holes)
# print(holes)

min_count = 1
start, end = holes[0]-0.5, holes[0]-0.5+L


while holes:
    current = holes.popleft()
    # print('current / start / end: ', current, start, end)
    if current > end:
        min_count += 1
        start = current-0.5
        end = start + L
        # print('min_count: ', min_count)

print(min_count)