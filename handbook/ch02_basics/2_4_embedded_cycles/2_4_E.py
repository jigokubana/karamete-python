"""
2.4.E - Зайка 5.
Анализирует местности и ищет зайцев. Опять.
Сложность: Time O(M), Space O(1).
"""


def landscape_analyzer_3(n: int) -> int:
    region_with_zaika: int = 0
    for _ in range(n):
        found_zaika: bool = False
        while True:
            line: str = input()
            if line == 'ВСЁ':
                break
            if 'зайка' in line:
                found_zaika = True
        if found_zaika:
            region_with_zaika += 1
    return region_with_zaika


if __name__ == "__main__":
    n: int = int(input())
    print(landscape_analyzer_3(n))
