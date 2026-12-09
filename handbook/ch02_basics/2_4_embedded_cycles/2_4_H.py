"""
2.4.H - Максимальная сумма.
Выводит победителя, который ввёл число, с наибольшей суммой цифр.
Сложность: Time O(1), Space O(1).
"""


def analyzer(b: int) -> int:
    result: int = 0
    while b:
        result += b % 10
        b //= 10
    return result


def summarizer(n: int) -> str:
    current_contender: str = input()
    current_number: int = analyzer(int(input()))
    for _ in range(n - 1):
        contender: str = input()
        number: int = analyzer(int(input()))
        if number > current_number:
            current_number = number
            current_contender = contender
        if number == current_number:
            current_contender = contender
    return current_contender


assert analyzer(123) == 6
assert analyzer(0) == 0


if __name__ == "__main__":
    n: int = int(input())
    print(summarizer(n))
