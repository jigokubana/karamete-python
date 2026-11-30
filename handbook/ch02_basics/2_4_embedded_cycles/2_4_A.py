"""
2.4.A - Таблица умножения.
Выводит таблицу умножения заданного размера.
Сложность: Time O(N^2), Space O(N^2).
"""


def build_multiplication_table(n: int) -> list[str]:
    result: list[str] = []
    for row in range(1, n + 1):
        current_row: list[str] = []
        for col in range(1, n + 1):
            current_row.append(str(row * col))
        result.append(" ".join(current_row))
    return result


assert build_multiplication_table(1) == ['1']
assert build_multiplication_table(3) == [
    '1 2 3',
    '2 4 6',
    '3 6 9'
]
assert build_multiplication_table(5) == [
    '1 2 3 4 5',
    '2 4 6 8 10',
    '3 6 9 12 15',
    '4 8 12 16 20',
    '5 10 15 20 25'
]


if __name__ == "__main__":
    n: int = int(input())
    print('\n'.join(build_multiplication_table(n)))
