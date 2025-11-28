from math import comb

N = 26
K = 5
M = 4
total_outcomes = comb(N, K)
favorable_outcomes = 0

for i in range(M, K + 1):
    favorable_outcomes += comb(K, i) * comb(N - K, K - i)

probability = favorable_outcomes / total_outcomes * 100
result = round(probability, 4)

print(f"Общее количество исходов = {total_outcomes}")
print(f"Количество благоприятных исходов: {favorable_outcomes}")
print(f"Вероятность выигрыша: {result}%")
