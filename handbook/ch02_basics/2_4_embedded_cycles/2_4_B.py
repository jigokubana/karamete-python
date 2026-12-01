"""
2.4.B - Не таблица умножения.
Создаёт не тьаблицу умножения заданного размера.
Сложность: Time O(N^2), Space O(N^2).
"""


size = int(input())
for second in range(1, size + 1):
    for first in range(1, size + 1):
        print(f'{first} * {second} = {first * second}')
