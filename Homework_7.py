
def get_valid_number(message):
    while True:
        try:
            number = int(input(message))

            return number
        except ValueError:
            print("Ошибка! Введите число.")

user_number1 = get_valid_number("Введите число №1 (начало диапазона): ")
user_number2 = get_valid_number("Введите число №2 (конец диапазона): ")
user_number3 = get_valid_number("Введите число №3 (FizzBuzz): ")

# Задание 1
# Пользователь вводит с клавиатуры два числа (нача-
# ло и конец диапазона). Требуется проанализировать все
# числа в этом диапазоне по следующему правилу: если
# число кратно 7, его надо выводить на экран.

print("\n")
def task_1(num1:int, num2:int):
    num_list = [num1, num2]
    result = ""
    for i in range(num_list[0], num_list[1]+1):
        if i % 7 == 0:
            result += str(i) + " "
        else:
            pass

    return "Числа кратные 7: " + result

print(task_1(user_number1, user_number2))

# Задание 2
# Пользователь вводит с клавиатуры два числа (нача-
# ло и конец диапазона). Требуется проанализировать все
# числа в этом диапазоне. Нужно вывести на экран:
# 1. Все числа диапазона;
# 2. Все числа диапазона в убывающем порядке;
# 3. Все числа, кратные 7;
# 4. Количество чисел, кратных 5.

print("\n")
def task_2(num1:int, num2:int):
    num_list = [num1, num2] if num1 < num2 else [num2, num1]
    result1 = ""
    result3 = ""
    result4 = 0
    for i in range(num_list[0], num_list[1]+1):
        result1 += str(i) + ", "
        if i % 7 == 0:
            result3 += str(i) + ", "

        if i % 5 ==0:
            result4 += 1

    return (f"Все числа диапазона: {result1}\n"
            f"Все числа диапазона в убывающем порядке: {', '.join(result1.rstrip(', ').split(', ')[::-1])}\n"
            f"Все числа, кратные 7: {result3}\n"
            f"Количество чисел, кратных 5: {result4}")

print(task_2(user_number1, user_number2))


# test = "11, 23, 34, 45, 56, "
# print(f"{test}                                     | {type(test).__name__}")
# print(f"{test.split(', ')}                       | {type(test.split(', ')).__name__}")
# print(f"{(', '.join(test.split(', ')))}                                     | {type(', '.join(test.split(', '))).__name__}")
# print("\n")
# print(f"{(', '.join(test.split(', ')[::-1]))}")
# print(f"{(', '.join(test.split(', '))[::-1])}")
# print("\n")
# print(f"{(', '.join(test.rstrip(', ').split(', ')[::-1]))}                                       | {type((', '.join(test.rstrip(', ').split(', ')[::-1]))).__name__}")


# Задание 3
# Пользователь вводит с клавиатуры два числа (начало
# и конец диапазона). Требуется проанализировать все числа
# в этом диапазоне.
# ??????????   Тут наверное должно быть одно число  ?????????
# Вывод на экран должен проходить по правилам, указанным ниже.
# Если число кратно 3 (делится на 3 без остатка) нужно
# вывести слово Fizz. Если число кратно 5 нужно вывести слово Buzz.
# Если число кратно 3 и 5 нужно вывести
# Fizz Buzz. Если число не кратно не 3 и 5 нужно вывести
# само число.

print("\n")
def task_3(num:int):
    return ("FizzBuzz" if num % 3 ==0 and num % 5 ==0 else
            "Fizz" if num % 3 == 0 else
            "Buzz" if num % 5 == 0 else
            "No match")

print(task_3(user_number3))
