"""
2.4.C - Новогоднее настроение.
Строит пирамидку из чисел от 1 до n: в i-й строке i чисел.
Сложность: Time O(n), Space O(1).
"""


def build_tree(n: int) -> None:
    current: int = 1
    row_size: int = 1

    while current <= n:
        count: int = 0
        while count < row_size and current <= n:
            if count > 0:
                print(" ", end="")
            print(current, end="")
            current += 1
            count += 1
        print()
        row_size += 1


if __name__ == "__main__":
    build_tree(int(input()))
