# Встроенная проверка даты
import datetime
from typing import Tuple

#1. Запрос даты рождения
def get_user_birthday() -> Tuple[int, int, int]:
    """
    Запрашивает у пользователя дату рождения
    Возвращает кортеж (день, месяц, год)
    """
    print("Введите дату вашего рождения")

    while True:
        try:
            day = int(input("День (1-31): "))
            if 1 <= day <= 31:
                break
            else:
                print("День должен быть от 1 до 31")
        except ValueError:
            print("Введите корректное число")

    while True:
        try:
            month = int(input("Месяц (1-12): "))
            if 1 <= month <= 12:
                break
            else:
                print("Месяц должен быть от 1 до 12")
        except ValueError:
            print("Введите корректное число")

    while True:
        try:
            year = int(input("Год (например, 1990): "))
            if 1900 <= year <= datetime.datetime.now().year:
                break
            else:
                print(f"Год должен быть от 1900 до {datetime.datetime.now().year}")
        except ValueError:
            print("Введите корректное число")

    return day, month, year

#2. Функция определения дня недели
def get_weekday(day: int, month: int, year: int) -> str:
    """
    Определяет день недели для заданной даты
    Возвращает название дня недели
    """
    try:
        date_obj = datetime.date(year, month, day)
        weekdays = ["Понедельник", "Вторник", "Среда",
                    "Четверг", "Пятница", "Суббота", "Воскресенье"]
        return weekdays[date_obj.weekday()]
    except ValueError as e:
        return f"Ошибка: {e}"

#3. Функция определения високосного года
def is_leap_year(year: int) -> bool:
    """
    Проверяет, является ли год високосным
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

#4. Функция определения возраста
def calculate_age(birth_day: int, birth_month: int, birth_year: int) -> int:
    """
    Вычисляет текущий возраст пользователя в полных годах
    """
    today = datetime.date.today()
    birth_date = datetime.date(birth_year, birth_month, birth_day)

    age = today.year - birth_date.year

    # Уменьшаем возраст, если день рождения в этом году еще не наступил
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age

#5. Функция отображения даты звездочками
def print_digital_clock_date(day: int, month: int, year: int):
    """
    Выводит дату в формате дд мм гггг с цифрами из звёздочек
    """
    # Словарь цифр для электронного табло (каждая цифра 5x3)
    digits = {
        '0': ['***', '* *', '* *', '* *', '***'],
        '1': ['  *', '  *', '  *', '  *', '  *'],
        '2': ['***', '  *', '***', '*  ', '***'],
        '3': ['***', '  *', '***', '  *', '***'],
        '4': ['* *', '* *', '***', '  *', '  *'],
        '5': ['***', '*  ', '***', '  *', '***'],
        '6': ['***', '*  ', '***', '* *', '***'],
        '7': ['***', '  *', '  *', '  *', '  *'],
        '8': ['***', '* *', '***', '* *', '***'],
        '9': ['***', '* *', '***', '  *', '***']
    }

    # Форматируем числа
    day_str = f"{day:02d}"
    month_str = f"{month:02d}"
    year_str = f"{year:04d}"

    # Собираем полную строку даты в формате дд мм гггг
    date_str = f"{day_str} {month_str} {year_str}"

    print(f"\nДата рождения в формате электронного табло ({date_str}):")
    print()

    # Печатаем цифры строка за строкой
    for row in range(5):
        for char in date_str:
            if char == ' ':
                print('   ', end=' ')  # Три пробела для пробела между числами
            else:
                print(digits[char][row], end=' ')
        print()  # Переход на новую строку

def main():
    """
    Основная функция программы
    """
    print("=" * 50)
    print("ПРОГРАММА ДЛЯ ОБРАБОТКИ ДАТЫ РОЖДЕНИЯ")
    print("=" * 50)

    try:
        # Получаем дату рождения
        day, month, year = get_user_birthday()

        print("\n" + "=" * 50)
        print(f"Введенная дата: {day:02d}.{month:02d}.{year}")
        print("=" * 50)

        # Определяем день недели
        weekday = get_weekday(day, month, year)
        print(f"Это был(а): {weekday}")

        # Проверяем високосный ли год
        leap_status = "високосный" if is_leap_year(year) else "не високосный"
        print(f"{year} год был {leap_status}")

        # Вычисляем возраст
        age = calculate_age(day, month, year)
        print(f"Вам сейчас: {age} лет")

        # Выводим дату на электронном табло
        print_digital_clock_date(day, month, year)

        print("\n" + "=" * 50)
        print("РАБОТА ПРОГРАММЫ ЗАВЕРШЕНА")
        print("=" * 50)

    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")
        print("Пожалуйста, запустите программу еще раз.")


def test_program():
    """Проверка на нескольких датах"""
    test_dates = [
        (15, 5, 2000),  # Обычная дата
        (29, 2, 2000),  # Високосный год
        (1, 1, 2020),  # Недавняя дата
    ]

    for day, month, year in test_dates:
        print(f"\nТест: {day:02d}.{month:02d}.{year}")
        print(f"День недели: {get_weekday(day, month, year)}")
        print(f"Високосный: {'да' if is_leap_year(year) else 'нет'}")
        print(f"Возраст: {calculate_age(day, month, year)}")

if __name__ == "__main__":
    main()
