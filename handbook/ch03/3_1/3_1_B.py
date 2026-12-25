"""
3.1.B - Кручу-верчу.
Выводит введённое слово вертикально.
Сложность: Time O(N), Space O(N).
"""


def vertikal() -> None:
    word = input()
    for letter in word:
        print(letter)


if __name__ == "__main__":
    vertikal()
