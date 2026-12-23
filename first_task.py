"""Задание 1. Подсчёт частоты слов в тексте."""

text = "I dunno what to write here, so I will leave this"

# Нижний регистр объединяет «Python» и «python».
words = text.lower().replace(",", "").split()

# set оставляет уникальные слова, count считает их вхождения.
word_freq = {word: words.count(word) for word in set(words)}

# Тот же подсчёт через цикл:
# word_freq = {}
# for word in words:
#     word_freq[word] = word_freq.get(word, 0) + 1

# max сравнивает слова по частоте.
most_common = max(word_freq, key=word_freq.get)

print(f"Словарь частот: {word_freq}")
print(f"Самое частое: {most_common} ({word_freq[most_common]} раз)")
