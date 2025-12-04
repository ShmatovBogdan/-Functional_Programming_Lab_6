# Написати генераторну функцію name_score_pairs(names: list[str], scores: dict[str, int]), яка:

# проходить по списку імен;
# для кожного імені повертає кортеж (name, score);
# якщо ім'я відсутнє в словнику оцінок – пропускає його або повертає (name, None) 
# (оберіть один варіант і задокументуйте його в docstring).

def name_score_pairs(names: list[str], scores: dict[str, int]):
    for name in names:
        yield (name, scores.get(name, None))

names = ["Іван", "Ольга"]
scores = {"Іван": 90, "Ольга": 85}

print(list(name_score_pairs(names, scores)))