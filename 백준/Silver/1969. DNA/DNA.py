from collections import Counter

N, M = map(int, input().split())
DNA = [input() for __ in range(N)]

answer = ''
Hamming_distance = 0
for idx in range(M):
    temp = []
    for d in DNA:
        temp.append(d[idx])
    cnt = list(Counter(temp).items())
    max_num = -1
    max_alphabet = 'Z'
    for i, j in cnt:
        if j > max_num or (j==max_num and i < max_alphabet):
            max_num = j
            max_alphabet = i
    answer += max_alphabet

    for i, j in cnt:
        if i != max_alphabet:
            Hamming_distance += j

print(answer)
print(Hamming_distance)



