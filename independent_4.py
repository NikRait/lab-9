"""Задание 4. Инверсия словаря с повторяющимися значениями."""


def invert_dict(mapping: dict) -> dict[object, list[object]]:
    """Группирует исходные ключи по значениям, пригодным для ключей словаря."""
    inverted: dict[object, list[object]] = {value: [] for value in mapping.values()}
    # Добавляем ключи в списки, чтобы одинаковые значения не затирали друг друга.
    for key, value in mapping.items():
        inverted[value].append(key)
    return inverted


if __name__ == "__main__":
    print(invert_dict({"Аня": 5, "Коля": 4, "Маша": 5}))
