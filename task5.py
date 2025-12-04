# Написати генераторну функцію flatten(data), яка:
# "розплющує" такі структури і послідовно генерує всі числа: 
# для прикладу вище -> 1, 2, 3, 4, 5, 6, 7.

def flatten(data):
    """Плоске проходження вкладених списків."""
    for item in data:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

data = [1, [2, 3], [4, [5, 6]], 7]
print(list(flatten(data)))  # [1, 2, 3, 4, 5, 6, 7]