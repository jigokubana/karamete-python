"""
2.4.R - Редизайн таблицы умножения.
Выводит таблицу умножения размера n x n с заданной шириной столбцов и
центрированием.
Сложность: Time O(n^2), Space O(n^2).
"""


def redesign_multiplication_table(n: int, width: int) -> list[str]:
    result: list[str] = []
    for row in range(1, n + 1):
        cells: list[str] = [f"{row * col:^{width}}" for col in range(1, n + 1)]
        row_str: str = "|".join(cells)
        result.append(row_str)
        if row < n:
            result.append("-" * len(row_str))
    return result


assert redesign_multiplication_table(3, 3) == [
    " 1 | 2 | 3 ",
    "-----------",
    " 2 | 4 | 6 ",
    "-----------",
    " 3 | 6 | 9 ",
]


if __name__ == "__main__":
    n: int = int(input())
    width: int = int(input())
    print("\n".join(redesign_multiplication_table(n, width)))
