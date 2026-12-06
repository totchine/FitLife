# Проект FitLife - MVP версия 1.0
import sys

# 1. Знакомство
# TODO: Спроси у пользователя имя и сохрани в переменную user_name
# TODO: Спроси возраст и сохрани в переменную user_age
# (не забудь преобразовать в число)
user_name = input("Добрый день! Подскажите, как к Вам обращаться: ")
try:
    user_age = int(input("Введите числом Ваш возраст: "))
except ValueError:
    print("Вы ввели некорректные данные возраст")
    sys.exit(1)

# 2. Сбор данных
# TODO: Запроси вес (в кг) и сохрани в user_weight (тип float)
# TODO: Запроси рост (в метрах, например 1.75)
# и сохрани в user_height (тип float)
try:
    user_weight = float(input("Введите Ваш вес в кг: "))
except ValueError:
    print("Вы ввели некорретные данные вес")
    sys.exit(1)

try:
    user_height = float(input("Ввелите Ваш рост в м, используйте точку: "))
except ValueError:
    print("Вы ввели некорректные данные рост")


# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
# TODO: Рассчитай bmi (Индекс массы тела)
try:
    bmi = user_weight / (user_height ** 2)
    bmi = round(bmi, 1)
except ZeroDivisionError:
    print("Вы ввели некорректные данные рост")
    sys.exit(1)

# Подсчет воды: вес * 30 мл
# TODO: Рассчитай water_needed
try:
    water_needed = user_weight * 30
    water_needed = water_needed / 1000
except ValueError:
    print("Вы ввели некорректные данные вес")
    sys.exit(1)

# 4. Вывод красивого результата
# TODO: Используй f-строку, чтобы вывести приветствие,
# например: "Привет, Иван!"
# TODO: Выведи возраст, ИМТ (округленный до 1 знака) и норму воды.
print()
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Ваш индекс массы тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_needed:.1f} л. в день")
print()
print("Расчет окончен. Будьте здоровы!")
