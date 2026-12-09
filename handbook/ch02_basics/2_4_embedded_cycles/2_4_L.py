"""
2.4.L - Числовой прямоугольник.
Выводит прямоугольник с высотой n и шириной m.
Сложность: Time O(n * m), Space O(1).
"""


def rectangle_maker(n: int, m: int) -> list[str]:
    result: list[str] = []
    current: int = 0
    width: int = len(str(n * m))
    for _ in range(1, n + 1):
        current_row: list[str] = []
        for _ in range(1, m + 1):
            current += 1
            current_row.append(f"{current:>{width}}")
        result.append(" ".join(current_row))
    return result


if __name__ == "__main__":
    n: int = int(input())
    m: int = int(input())
    print("\n".join(rectangle_maker(n, m)))
