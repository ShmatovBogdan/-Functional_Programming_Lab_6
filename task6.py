# Написати дві функції:

# dict_to_tuples(d: dict) -> list[tuple] повертає список кортежів у форматі (key, value) 
# для кожної пари в словнику.

# tuples_to_dict(pairs: list[tuple]) -> dict перетворює список кортежів (key, value) 
# назад у словник. Якщо ключ повторюється – останнє значення перезаписує попереднє.

def dict_to_tuples(d: dict) -> list[tuple]:
    return [(k, v) for k, v in d.items()]


def tuples_to_dict(pairs: list[tuple]) -> dict:
    result = {}
    for k, v in pairs:
        result[k] = v
    return result

d = {"a": 1, "b": 2}
pairs = dict_to_tuples(d)
print(pairs) # [('a', 1), ('b', 2)]
print(tuples_to_dict(pairs)) # {'a': 1, 'b': 2}