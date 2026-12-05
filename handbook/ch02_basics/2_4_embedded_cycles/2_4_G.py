"""
2.4.G - На старт! Внимание! Марш!
Атоматизирует процесс отсчёта на велогонках.
Сложность: Time O(), Space O().
"""


def otshet(n: int) -> None:
    start: int = 3
    player: int = 1
    while player != n + 1:
        countdown = start
        while countdown > 0:
            print(f'До старта {countdown} секунд(ы)')
            countdown -= 1
        start += 1
        print(f'Старт {player}!!!')
        player += 1


if __name__ == "__main__":
    n: int = int(input())
    otshet(n)
