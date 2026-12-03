"""
2.3.T - Хайпанём немножечко.
Выводит номер первого блока, у которого неправильный хэш, или -1, если все хэши
в блокчейне правильные.
Сложность: Time O(N), Space O(1)
"""


def hash_analyzer() -> int:
    prev_h: int = 0
    for i in range(int(input())):
        b: int = int(input())
        h: int = b % 256
        r: int = (b // 256) % 256
        m: int = b // (256 ** 2)
        expected_h: int = (37 * (m + r + prev_h)) % 256
        if h >= 100 or h != expected_h:
            return i
        prev_h = h
    return -1


if __name__ == "__main__":
    print(hash_analyzer())
