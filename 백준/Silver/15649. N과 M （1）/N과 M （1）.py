N, M = map(int, input().split())

arr = []
def backtracking():
    if len(arr) == M:
        print(*arr)
        return

    for i in range(1, N+1):
        if i not in arr:
            arr.append(i)
            backtracking()
            arr.pop()


backtracking()