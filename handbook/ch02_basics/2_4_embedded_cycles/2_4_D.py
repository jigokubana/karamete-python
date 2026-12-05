"""
2.4.D - Суммарная сумма.
Выводит общую сумму цифр всех введённых чисел кроме первого.
Сложность: Time O(N), Space O(1).
"""


def summarizer(n: int) -> int:
    number: int = 0
    result: int = 0
    for _ in range(n):
        number: int = int(input())
        while number > 0:
            result += number % 10
            number //= 10
    return result


if __name__ == "__main__":
    n: int = int(input())
    print(summarizer(n))
