"""
2.3.S - Игра в «Угадайку».
Угадывает загаданное число от 1 до 1000 методом бинарного поиска.
Сложность: время O(log n), память O(1), где n = 1000 — размер диапазона.
"""


def number_seeker() -> None:
    low: int = 1
    high: int = 1000
    while low <= high:
        mid: int = (low + high) // 2
        print(mid)
        answer: str = input().strip()
        if answer == 'Угадал!':
            break
        elif answer == 'Больше':
            low = mid + 1
        elif answer == 'Меньше':
            high = mid - 1


if __name__ == "__main__":
    number_seeker()
