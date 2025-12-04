# Реалізувати клас-ітератор KeyFilterIterator, який:

# у конструкторі приймає:

# словник d: dict,
# множину/список дозволених ключів allowed_keys;
# при ітерації повертає кортежі (key, value) тільки для тих ключів, 
# які містяться в allowed_keys і присутні в словнику.

class KeyFilterIterator:
    def __init__(self, d: dict, allowed_keys):
        self.d = d
        self.allowed_keys = set(allowed_keys)
        self.keys = iter(d.items())

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            key, value = next(self.keys)
            if key in self.allowed_keys:
                return (key, value)

d = {"a": 1, "b": 2, "c": 3}
allowed = {"b", "c", "x"}

it = KeyFilterIterator(d, allowed)
print(list(it))  # [('b', 2), ('c', 3)]