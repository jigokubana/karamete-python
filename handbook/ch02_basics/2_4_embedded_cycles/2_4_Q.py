"""
2.4.Q - А роза упала на лапу Азора 3.0.
Принимает количество входов и выводит сколько выходов являются полиндромом.
Сложность: Time O(n + S), Space O(L).
"""


n: int = int(input())
result: int = 0
for _ in range(n):
    s = input().strip()
    if s == s[::-1]:
        result += 1
print(result)
