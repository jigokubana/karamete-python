"""
3.1.A - Азбука.
Выводит YES если первые буквы введёных слов подходят алфавитному порядку, иначе
выводит NO.
Сложность: Time O(n), Space O(1).
"""


n: int = int(input())
count: int = 0
for _ in range(n):
    word = input()
    if word[0] in 'абв':
        count += 1
print('YES' if count == n else 'NO')
