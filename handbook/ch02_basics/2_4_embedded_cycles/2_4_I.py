"""
2.4.I - Большое число.
Собирает самое большое число из самых больших цифр каждой введённой строки.
Сложность: Time O(b * log d), Space O(1).
"""


def analyzer(n: int) -> int:
    current_max: int = 0
    while n:
        if n % 10 > current_max:
            current_max = n % 10
        n //= 10
    return current_max


def biggest_number_maker(b: int) -> str:
    result: str = ''
    for _ in range(b):
        number: int = int(input())
        result += str(analyzer(number))
    return result


assert analyzer(123) == 3
assert analyzer(0) == 0
assert analyzer(222) == 2


if __name__ == "__main__":
    b: int = int(input())
    print(biggest_number_maker(b))
