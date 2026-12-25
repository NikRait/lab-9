import re
from typing import Iterable, Iterator

# Задача 1. Инвентарь

def add_item(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Добавляет товар или увеличивает его количество."""
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    # Для нового товара начинаем отсчёт с нуля.
    inventory[name] = inventory.get(name, 0) + quantity


def remove_item(
    inventory: dict[str, int], name: str, quantity: int | None = None
) -> None:
    """Удаляет товар целиком или уменьшает его количество."""
    if name not in inventory:
        raise KeyError(f"Товара {name!r} нет в инвентаре")
    # Без указания количества удаляем весь товар и выходим из функции.
    if quantity is None:
        del inventory[name]
        return
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    # При списании всего остатка удаляем ключ, а не храним ноль.
    if quantity >= inventory[name]:
        del inventory[name]
    else:
        inventory[name] -= quantity


def update_quantity(
    inventory: dict[str, int], name: str, quantity: int
) -> None:
    """Устанавливает точное количество товара."""
    # Обновляем существующую запись; новый товар нужно добавить отдельно.
    if name not in inventory:
        raise KeyError(f"Товара {name!r} нет в инвентаре")
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    inventory[name] = quantity


def inventory_demo() -> None:
    """Демонстрация работы со словарём инвентаря."""
    # Ключ словаря — название товара, значение — количество единиц.
    inventory: dict[str, int] = {}

    # Повторное добавление яблок увеличивает остаток с 10 до 13.
    add_item(inventory, "яблоки", 10)
    add_item(inventory, "груши", 5)
    add_item(inventory, "яблоки", 3)
    print("После добавления:", inventory)

    # Списываем часть яблок, затем пробуем удалить всю запись.
    remove_item(inventory, "яблоки", 4)
    print("После уменьшения:", inventory)

    update_quantity(inventory, "груши", 8)
    print("После обновления:", inventory)

    remove_item(inventory, "яблоки")
    print("После удаления:", inventory)


# Задача 2. Общие слова двух текстов

def extract_words(text: str) -> set[str]:
    """Возвращает множество слов текста в нижнем регистре."""
    # Выражение ищет группы русских и английских букв.
    # Пробелы, цифры и знаки препинания разделяют такие группы.
    return set(re.findall(r"[а-яёa-z]+", text.lower()))


def common_words(first_text: str, second_text: str) -> set[str]:
    """Находит слова, встречающиеся в обоих текстах."""
    # Пересечение возвращает каждое общее слово один раз.
    return extract_words(first_text) & extract_words(second_text)


def words_demo() -> None:
    """Демонстрация пересечения множеств слов."""
    text1 = "Python — это язык программирования для анализа данных."
    text2 = "Python используют для анализа данных и машинного обучения."

    common = common_words(text1, text2)
    # Сортируем только для вывода: у множества нет заданного порядка.
    print("Общие слова:", sorted(common))


# Задача 3. Генератор batch_generator


def batch_generator(iterable: Iterable[object], size: int) -> Iterator[list[object]]:
    """Лениво разбивает iterable на подсписки заданного размера."""
    if size <= 0:
        raise ValueError("Размер подсписка должен быть положительным")

    # Накапливаем одну порцию и отдаём её сразу после заполнения.
    batch: list[object] = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            # Для следующей порции создаём список, чтобы не менять выданный.
            batch = []
    # Если остались элементы, выдаём их неполной порцией.
    if batch:
        yield batch


def batch_demo() -> None:
    """Демонстрация ленивого разбиения списка на части."""
    # Десять элементов дают три полные порции по три и остаток из одного.
    data = list(range(10))
    print("Исходный список:", data)
    print("Части по 3 элемента:")
    for part in batch_generator(data, 3):
        print(" ", part)


# При прямом запуске показываем результаты всех трёх задач по порядку.
if __name__ == "__main__":
    print("Задача 1. Инвентарь")
    inventory_demo()
    print("\nЗадача 2. Общие слова")
    words_demo()
    print("\nЗадача 3. batch_generator")
    batch_demo()
