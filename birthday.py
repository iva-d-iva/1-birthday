# Встроенная проверка даты

from _datetime import datetime

# 1. Запрос даты рождения
def input_birth_date():
    day = int(input("Введите день рождения: "))
    month = int(input("Введите месяц рождения: "))
    year = int(input("Введите год рождения: "))
    return day, month, year

# 2. Функция определения дня недели
def get_day_of_week(day, month, year):
    date_obj = datetime(year, month, day)
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
    return days[date_obj.weekday()]

# 3. Функция определения високосного года
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# 4. Функция определения возраста
def calculate_age(day, month, year):
    today = datetime.now()
    age = today.year - year

    # Уменьшаем возраст, если день рождения в этом году еще не наступил

    if (month, day) > (today.month, today.day):
        age -= 1

    return age

# 5. Функция отображения даты звёздочками
def print_digital_date(day, month, year):
    # Представление цифр звёздочками
    digits = {
        '0': ['***', '* *', '* *', '* *', '***'],
        '1': [' * ', '** ', ' * ', ' * ', '***'],
        '2': ['***', '  *', '***', '*  ', '***'],
        '3': ['***', '  *', '***', '  *', '***'],
        '4': ['* *', '* *', '***', '  *', '  *'],
        '5': ['***', '*  ', '***', '  *', '***'],
        '6': ['***', '*  ', '***', '* *', '***'],
        '7': ['***', '  *', ' * ', '*  ', '*  '],
        '8': ['***', '* *', '***', '* *', '***'],
        '9': ['***', '* *', '***', '  *', '***'],
        ' ': ['   ', '   ', '   ', '   ', '   ']
    }

    # Форматируем дату как строку "дд мм гггг"
    date_str = f"{day:02d} {month:02d} {year}"

    # Печатаем построчно
    print("\nДата рождения в формате дд мм гггг:")
    for row in range(5):
        line = ""
        for char in date_str:
            if char in digits:
                line += digits[char][row] + " "
            else:
                line += "     "
        print(line)

# Основная программа
def main():
    print("Программа для стилистического преобразования чисел")
    print("-" * 40)

    # 1. Ввод данных
    day, month, year = input_birth_date()

    # 2. Определение дня недели
    weekday = get_day_of_week(day, month, year)
    print(f"\n1. День недели: {weekday}")

    # 3. Проверка високосного года
    leap = "является високосным" if is_leap_year(year) else "не является високосным"
    print(f"2. Год {year} {leap}")

    # 4. Определение возраста

    age = calculate_age(day, month, year)
    print(f"3. Ваш возраст: {age}")

    # 5. Вывод даты звёздочками
    print_digital_date(day, month, year)

if __name__ == "__main__":
    main()
