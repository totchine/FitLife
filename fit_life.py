# Проект FitLife - MVP версия 1.0
import sys

# константы
WATER_NORM = 30  # мл воды на кг веса в день
ML_IN_ONE_LITER = 1000


# 1. Знакомство
user_name = input("Добрый день! Подскажите, как к Вам обращаться: ")
try:
    user_age = int(input("Введите числом Ваш возраст: "))
except ValueError:
    print("Вы ввели некорректные данные возраст")
    sys.exit(1)

# 2. Сбор данных
try:
    user_weight = float(input("Введите Ваш вес в кг: "))
except ValueError:
    print("Вы ввели некорретные данные - вес.")
    sys.exit(1)
try:
    user_height = float(input("Ввелите Ваш рост в м, используйте точку: "))
except ValueError:
    print("Вы ввели некорректные данные - рост.")


# 3. Логика расчетов (Функции как "черный ящик": используем арифметику)
# Формула ИМТ: вес разделить на (рост в квадрате)
try:
    bmi = round(user_weight / (user_height ** 2), 1)
except ZeroDivisionError:
    print("Вы ввели некорректные данные - рост.")
    sys.exit(1)

# Подсчет воды: вес * 30 мл, перевод в кг

try:
    water_needed = round(user_weight * WATER_NORM / ML_IN_ONE_LITER, 1)
except ValueError:
    print("Вы ввели некорректные данные - вес.")
    sys.exit(1)

# 4. Вывод красивого результата
print()
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Ваш индекс массы тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_needed} л. в день")
print()
print("Расчет окончен. Будьте здоровы!")
