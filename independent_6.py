"""Задание 6. Бесконечный генератор простых чисел."""

from collections.abc import Iterator


def is_prime(number: int) -> bool:
    """Проверяет, простое ли число."""
    if number < 2:
        return False

    divisor = 2
    # У составного числа есть делитель не больше квадратного корня.
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def prime_generator() -> Iterator[int]:
    """Бесконечно выдаёт простые числа по возрастанию."""
    number = 2
    while True:
        if is_prime(number):
            yield number
        number += 1


def first_primes(amount: int) -> list[int]:
    """Берёт заданное количество чисел из генератора."""
    primes = prime_generator()
    return [next(primes) for _ in range(amount)]


if __name__ == "__main__":
    print("Первые 20 простых чисел:", *first_primes(20))
