import sys
from collections import Counter


N = int(sys.stdin.readline())
arr = [int(sys.stdin.readline()) for __ in range(N)]
arr.sort()

print(int(round(sum(arr)/N, 0)))
print(arr[N//2])

temp = Counter(arr)
max_num = max(temp.values())
t = []
for k, v in temp.items():
    if v == max_num:
        t.append(k)
t.sort()
if len(t) > 1:
    print(t[1])
else:
    print(t[0])

print(arr[N-1] - arr[0])