"""
2.4.O - Числовая змейка 2.0.
Выводит изменённую числовую змейку.
Сложность: Time O(n * m), Space O(n).
"""


def zmeika2_maker(n: int, m: int) -> list[str]:
    result: list[str] = []
    number: int = 0
    width: int = len(str(n * m))
    for row in range(n):
        current_row: list[str] = []
        for col in range(m):
            if col % 2 != 0:
                number = (col * n + n - row)
            else:
                number = (col * n + row + 1)
            current_row.append(f"{number:>{width}}")
        result.append(" ".join(current_row))
    return result


assert zmeika2_maker(2, 3) == ['1 4 5', '2 3 6']
assert zmeika2_maker(1, 1) == ['1']


if __name__ == "__main__":
    n: int = int(input())
    m: int = int(input())
    print("\n".join(zmeika2_maker(n, m)))
