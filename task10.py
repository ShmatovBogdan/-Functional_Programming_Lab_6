# Написати генераторну функцію running_stats(numbers: list[float]), яка:

# послідовно проходить по списку чисел;

# після кожного нового числа x генерує кортеж:

# (count, current_sum, average), де:
# count — кількість оброблених елементів,
# current_sum — сума всіх оброблених елементів,
# average — поточне середнє значення.

def running_stats(numbers: list[float]):
    count = 0
    current_sum = 0
    for x in numbers:
        count += 1
        current_sum += x
        average = current_sum / count
        yield (count, current_sum, average)

print(list(running_stats([10, 20, 30])))