# написати функцію aggregate_pairs(pairs: list[tuple[str, int]]) -> dict[str, int], яка:

# формує словник product -> total_quantity;
# однакові ключі агрегуються (у прикладі "apple" -> 3 + 2 = 5).
# використати перебір списку та роботу зі словником (без Counter).

def aggregate_pairs(pairs: list[tuple[str, int]]) -> dict[str, int]:
    result = {}
    for key, value in pairs:
        if key in result:
            result[key] += value
        else:
            result[key] = value
    return result

pairs = [("apple", 3), ("banana", 5), ("apple", 2), ("orange", 4)]
print(aggregate_pairs(pairs))  # {'apple': 5, 'banana': 5, 'orange': 4}