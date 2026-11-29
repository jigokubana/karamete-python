"""
2.3.Q - Чётная чистота.
Очищает введённое число от чётных чисел.
Сложность: Time O(D), Space O(D).
"""


number = int(input())
result: list[int] = []
while number != 0:
    ld = number % 10
    if ld % 2 == 1:
        result.append(ld)
    number = number // 10
result.reverse()

print(*result, sep="")
