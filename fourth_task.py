"""Телефонная книга: добавление, поиск и удаление контактов."""
import re

PHONE_NUMBER = 	r'^\+?[0-9]{2,14}$'

def main() -> None:
    """Запускает меню телефонной книги."""
    contacts: dict[str, str] = {}

    while True:
        print("\nТЕЛЕФОННАЯ КНИГА")
        print("1. Добавить контакт")
        print("2. Найти контакт")
        print("3. Удалить контакт")
        print("4. Показать все контакты")
        print("0. Выход")

        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            name = input("Введите имя: ").strip().casefold()
            phone = input("Введите номер телефона: ").strip().replace(" ", "")

            if not name or not phone:
                print("Имя и номер телефона не должны быть пустыми.")
                continue
            if len(phone) > 16 or not re.fullmatch(PHONE_NUMBER, phone):
                print("Такого номера не существует")
                continue

            if name in contacts:
                print("Контакт с таким именем уже существует.")
            else:
                print("Контакт добавлен.")
                contacts[name] = phone


        elif choice == "2":
            name = input("Введите имя для поиска: ").strip().casefold()

            if name in contacts:
                print(f"{name}: {contacts[name]}")
            else:
                print("Контакт не найден.")

        elif choice == "3":
            name = input("Введите имя для удаления: ").strip().casefold()

            if name in contacts:
                del contacts[name]
                print("Контакт удалён.")
            else:
                print("Контакт не найден.")

        elif choice == "4":
            if not contacts:
                print("Телефонная книга пуста.")
            else:
                for name, phone in contacts.items():
                    print(f"{name}: {phone}")

        elif choice == "0":
            print("Программа завершена.")
            break

        else:
            print("Такого пункта меню нет.")


if __name__ == "__main__":
    main()
