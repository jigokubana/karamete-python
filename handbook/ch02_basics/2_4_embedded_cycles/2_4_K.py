"""
2.4.K - Простая задача 3.0.
Выводит количество простых чисел из всех введённых.
Сложность: Time O(b * sqrt(n)), Space O(1).
"""
from math import isqrt


def analyzer(n: int) -> int | None:
    is_prime = n >= 2
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            is_prime = False
            break
    return n if is_prime else None


def prime(b: int) -> int:
    count: int = 0
    for _ in range(b):
        n: int | None = analyzer(int(input()))
        if not isinstance(n, int):
            continue
        else:
            count += 1
    return count


assert analyzer(2) == 2
assert analyzer(3) == 3
assert analyzer(4) is None


if __name__ == "__main__":
    b: int = int(input())
    print(prime(b))
