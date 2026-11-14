# Задание 2
# Пользователь вводит с клавиатуры диаметр окружности.
# В зависимости от выбора пользователя посчитать площадь или периметр окружности.

# """
# ---START_2---

def task2(num, choice):
    p = 3.14
    if choice.lower() == "площадь":
        return f"Площадь окружности равна: {p * (num**2 / 4):.2f}"
    else:
        return f"Периметр окружности равен: {p * num:.2f}"

while True:   #Бесконечный цикл
    try:
        circle_diameter = float(input("Введите диаметр окружности: "))
        if circle_diameter <= 0:
            print("Ошибка! Диаметр должен быть больше нуля.")
            continue
        break
    except ValueError:
        print("Ошибка! Введите число.")

user_choice = input("Что необходимо найти? ('Площадь' или 'Периметр')")

while user_choice.lower() not in ("площадь", "периметр"):
    user_choice = input("Введите 'Площадь' или 'Периметр': ")

print(task2(circle_diameter, user_choice))


# ---END_2---
# """

# Задание 3
# Пользователь вводит с клавиатуры стоимость одной игровой приставки,
# их количество и процент скидки. В зависимости от выбора пользователя
# посчитать общую сумму заказа или стоимость одной приставки с учетом скидки.

# """
# ---START_3---

def task3(price,amount,sale):
    return f"Общая сумма для {amount}шт по цене {price:.2f}р, с учетом скидки в {sale}% равна: {(amount * price) * (1 - 0.01 * sale):.2f}р"


def get_valid_number(message):
    while True:
        try:
            number = float(input(message))

            if number <= 0:
                print("Ошибка! Число должно быть больше нуля.")
                continue

            return number

        except ValueError:
            print("Ошибка! Введите число.")


user_price = get_valid_number("Введите цену приставки (р): ")
user_amount = int(get_valid_number("Введите количество приставок (шт): "))

while True:
    try:
        user_sale = float(input("Введите процент скидки для приставок (%): "))
        if user_sale < 0 or user_sale > 100:
            print("Ошибка! Скидка должна быть от 0 до 100%.")
            continue
        break
    except ValueError:
        print("Ошибка! Введите цифру.")

print(task3(user_price, user_amount, user_sale))

# ---END_3---
# """