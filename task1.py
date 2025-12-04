# Написати генераторну функцію even_in_range(start: int, end: int), яка:

# генерує парні числа в діапазоні [start, end] включно;
# не створює проміжний список, а повертає значення через yield.
# Продемонструвати використання генератора в циклі for і через list().

def even_in_range(start: int, end: int):
    for n in range(start, end + 1):
        if n % 2 == 0:
            yield n

print("Через for:")
for x in even_in_range(3, 12):
    print(x, end=" ")

print("\nЧерез list():")
print(list(even_in_range(3, 12)))