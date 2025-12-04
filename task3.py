# Написати генераторну функцію substrings(s: str), яка послідовно генерує всі підрядки заданого рядка s фіксованої довжини k.

# Функція має вигляд: substrings(s: str, k: int).
# Якщо k більше за довжину рядка – генератор не має повертати жодного значення.
# Продемонструвати роботу з рядком "abcdef" і k = 3 → "abc", "bcd", "cde", "def"

def substrings(s: str, k: int):
    for i in range(len(s) - k + 1):
        yield s[i:i + k]

print(list(substrings("abcdef", 3)))  # ['abc', 'bcd', 'cde', 'def']