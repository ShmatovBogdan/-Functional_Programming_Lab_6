# написати функцію filter_dict(d: dict[str, int], threshold: int) -> dict[str, int], яка:

# повертає новий словник тільки з тими елементами, де значення більше threshold;
# реалізувати фільтрацію через генераторний вираз або через власний генератор, 
# що перебирає .items().

def filter_dict(d: dict[str, int], threshold: int) -> dict[str, int]:
    return {k: v for k, v in d.items() if v > threshold}

products = {
    "apple": 25,
    "banana": 40,
    "orange": 30,
    "kiwi": 55,
}

print(filter_dict(products, 35))