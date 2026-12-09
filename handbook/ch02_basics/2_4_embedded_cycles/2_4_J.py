"""
2.4.J - Мы делили апельсин.
Делит дольки апельсина поровну между всеми участниками.
Сложность: Time O(n^3), Space O(1).
"""


def count(n: int) -> None:
    print('А Б В')
    for a in range(1, n):
        for b in range(1, n):
            for c in range(1, n):
                if a + b + c == n:
                    print(a, b, c)


if __name__ == "__main__":
    n: int = int(input())
    count(n)
