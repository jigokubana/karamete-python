"""
2.4.F - НОД 2.0.
Выводит НОД введённых чисел.
Сложность: Time O(N * log(M)), Space O(1).
"""


def NOD(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def NOD_many(n: int) -> int:
    current_number: int = int(input())
    for _ in range(n - 1):
        if current_number == 1:
            int(input())
            continue
        number: int = int(input())
        current_number = NOD(current_number, number)
    return current_number


if __name__ == "__main__":
    n: int = int(input())
    print(NOD_many(n))
