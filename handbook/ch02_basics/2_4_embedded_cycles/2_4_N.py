"""
2.4.M - Числовая змейка.
Выводит числовую змейку.
Сложность: Time O(n * m), Space O(n).
"""


def zmeika_maker(n: int, m: int) -> list[str]:
    result: list[str] = []
    number: int = 0
    width: int = len(str(n * m))
    for row in range(n):
        current_row: list[str] = []
        for col in range(m):
            if row % 2 == 0:
                number = (row * m + col + 1)
            else:
                number = (row * m + m - col)
            current_row.append(f"{number:>{width}}")
        result.append(" ".join(current_row))
    return result


assert zmeika_maker(2, 3) == ['1 2 3', '6 5 4']
assert zmeika_maker(1, 1) == ['1']


if __name__ == "__main__":
    n: int = int(input())
    m: int = int(input())
    print("\n".join(zmeika_maker(n, m)))
