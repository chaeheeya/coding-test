N = int(input())
stairs = [0]
for __ in range(N):
    stairs.append(int(input()))

dp = [0] * (N+1)
dp[1] = stairs[1]
if N >= 2:
    dp[2] = stairs[1] + stairs[2]

for idx in range(3, N+1):
    dp[idx] = max(dp[idx-2], dp[idx-3] + stairs[idx-1]) + stairs[idx]
print(dp[-1])
