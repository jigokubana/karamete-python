"""
2.3.R - Простая задача 2.0.
Выводит произведение простых неубывающих чисел, которое в результате выводит
исходное.
Сложность: Time O(sqrt(N)), Space O(log N).
"""


def factorize(n: int) -> list[str]:
    d: int = 2
    factors: list[str] = []
    if n == 1:
        return ['1']
    while d * d <= n:
        if n % d == 0:
            factors.append(str(d))
            n //= d
        else:
            d += 1
    if n > 1:
        factors.append(str(n))
    return factors


assert factorize(120) == ['2', '2', '2', '3', '5']
assert factorize(98) == ['2', '7', '7']
assert factorize(1) == ['1']
assert factorize(7) == ['7']
assert factorize(2) == ['2']


if __name__ == "__main__":
    n: int = int(input())
    print(' * '.join(factorize(n)))
