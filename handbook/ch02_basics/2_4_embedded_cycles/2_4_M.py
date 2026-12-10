"""
2.4.M - Числовой прямоугольник 2.0.
Выводит другой прямоугольник с высотой n и шириной m.
Сложность: Time O(n * m), Space O(n).
"""


def rectangle_maker(n: int, m: int) -> list[str]:
    result: list[str] = []
    number: int = 0
    width: int = len(str(n * m))
    for row in range(n):
        current_row: list[str] = []
        for col in range(m):
            number = col * n + row + 1
            current_row.append(f"{number:>{width}}")
        result.append(" ".join(current_row))
    return result


assert rectangle_maker(2, 3) == ['1 3 5', '2 4 6']
assert rectangle_maker(1, 1) == ['1']


if __name__ == "__main__":
    n: int = int(input())
    m: int = int(input())
    print("\n".join(rectangle_maker(n, m)))
