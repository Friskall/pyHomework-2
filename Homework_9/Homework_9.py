from objects import *

# Задание 1
print(f"Задание 1\n"
+"Пользователь вводит с клавиатуры два числа. Нужно посчитать отдельно сумму четных,\n"
+"нечетных и чисел, кратных 9 в указанном диапазоне, а также\n"
+"среднеарифметическое каждой группы.\n")

# """

user_num1a=PositiveNumbers.input_number("Type number 1: ")
user_num1b=PositiveNumbers.input_number("Type number 2: ")

def task_1(num1:int=1, num2:int=1):
        res_pos = 0
        res_neg = 0
        total_pos = []
        total_neg = []
        for i in range(num1 if num1 < num2 else num2, (num2 if num1 < num2 else num1)+5):
            if i % 2 == 0 and i % 9 == 0:
                res_pos += i
                total_pos.append(i)
            elif i % 2 != 0 and i % 9 == 0:
                res_neg += i
                total_neg.append(i)

        return (
                   f"\nTotal summ of positive {total_pos} numbers = {res_pos:.2f}"
                + (f"\nAverage of positive numbers: {res_pos / len(total_pos):.2f}" if len(total_pos) > 0 else "\nZero possitive numbers")
                +  f"\nTotal summ of negative {total_neg} numbers = {res_neg:.2f}"
                + (f"\nAverage of negative numbers: {res_neg / len(total_neg):.2f}" if len(total_neg) > 0 else "\nZero negative numbers")
        )

print(task_1(user_num1a, user_num1b))

# """

# Задание 2
print("\nЗадание 2\n"
+"Пользователь вводит с клавиатуры длину линии и символ для заполнения линии.\n"
+"Нужно отобразить на экране вертикальную линию из введенного символа,\n"
+"указанной длины.\n")

# """

user_num2a = PositiveNumbers.input_number("Type length of the line: ")
user_str2a = Strings.input_string("Type the symbol of the line: ")

def task_2(num:int=1, string:str="*"):

    for i in range(int(num)):
        print(string)

print("\n")
task_2(user_num2a, user_str2a)

# """

# Задание 3
print("\nЗадание 3\n"
+"Пользователь вводит с клавиатуры числа. Если число больше нуля нужно вывести надпись\n"
+"«Number is positive», если меньше нуля «Number is negative», если равно нулю\n"
+"«Number is equal to zero». Когда пользователь вводит число 7 программа прекращает\n"
+"свою работу и выводит на экран надпись «Good bye!»\n")

# """

user_num3a = Numbers.input_number("Type any number: ")

def task_3(num:int=1):
    if num == 7:
        return "Good bye!"

    if num > 0:
        return f"{num}: Number is positive"
    elif num < 0:
        return f"{num}: Number is negative"
    elif num == 0:
        return f"{num}: Number is equal to zero"

print(task_3(user_num3a))

# """

# Задание 4
print("\nЗадание 4\n"
+"Пользователь вводит с клавиатуры числа. Программа должна подсчитывать сумму,\n"
+"максимум и минимум, введенных чисел. Когда пользователь вводит число 7 программа\n"
+"прекращает свою работу и выводит на экран надпись «Good bye!»\n")

# """

user_list4a = Numbers.input_list("Type numbers(separated by space): ")

def task_4(*args):
    summ = 0

    for num in args:
        if len(args) == 1 and num == 7:
            return "Good bye!"
        summ += num
    return (f"summ of {args} = {summ}\n"
            +f"{min(args)} is minimal number\n"
            +f"{max(args)} is maximal number")


print(task_4(*user_list4a))

# """
