# Реалізувати власний клас-ітератор SkipIterator, який:

# приймає список і ціле число step;
# при ітерації повертає кожен step-ий елемент списку 
# (наприклад, при step = 2 - елементи з індексами 0, 2, 4, ...).

class SkipIterator:
    def __init__(self, data, step: int):
        self.data = data
        self.step = step
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        value = self.data[self.index]
        self.index += self.step
        return value

it = SkipIterator([10, 20, 30, 40, 50], step=2)
print(list(it))