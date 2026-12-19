def fibonacci():
    """Бесконечный генератор чисел Фибоначчи."""
    # a — текущее число, b — следующее.
    a, b = 0, 1
    while True:
        # yield выдаёт a и приостанавливает генератор.
        yield a
        a, b = b, a + b


fib = fibonacci()

print("Первые 10 чисел Фибоначчи:")
# Цикл запрашивает только 10 чисел.
for _ in range(10):
    print(next(fib), end=" ")
print()
