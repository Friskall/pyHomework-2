from objects import Numbers, PositiveNumbers, Strings

# Задание 1
print(
    "Задание 1\n"
    "Пользователь вводит с клавиатуры два числа. Нужно посчитать отдельно сумму четных,\n"
    "нечетных и чисел, кратных 9 в указанном диапазоне, а также\n"
    "среднеарифметическое каждой группы.\n")

# """

user_num1a=Numbers.input_number("Type number 1: ")
user_num1b=Numbers.input_number("Type number 2: ")

def task_1(num1=1, num2=1):
        res_even = 0
        res_odd = 0
        res_9 = 0
        total_even = []
        total_odd = []
        total_9 = []
        for i in range(int(min(num1, num2)), int(max(num1, num2)) + 1):
            if i % 2 == 0:
                res_even += i
                total_even.append(i)
            elif i % 2 != 0:
                res_odd += i
                total_odd.append(i)
            if i % 9 == 0:
                res_9 += i
                total_9.append(i)

        return (
                   f"\nTotal of even {total_even} numbers = {res_even:.2f}"
                + (f"\nAverage of even numbers: {res_even / len(total_even):.2f}" if len(total_even) > 0 else "\nNo even numbers")
                +  f"\nTotal of odd {total_odd} numbers = {res_odd:.2f}"
                + (f"\nAverage of odd numbers: {res_odd / len(total_odd):.2f}" if len(total_odd) > 0 else "\nNo odd numbers")
                + f"\nTotal of number divided by 9 {total_9} = {res_9:.2f}"
                + (f"\nAverage of number divided by 9: {res_9 / len(total_9):.2f}" if len(total_9) > 0 else "\nNo numbers divided by 9")
        )
print(task_1(user_num1a, user_num1b))

# """

# Задание 2
print("\nЗадание 2\n"
      "Пользователь вводит с клавиатуры длину линии и символ для заполнения линии.\n"
      "Нужно отобразить на экране вертикальную линию из введенного символа,\n"
      "указанной длины.\n")

# """

user_num2a = PositiveNumbers.input_number("Type length of the line: ")
user_str2a = Strings.input_string("Type the symbol of the line: ")

def task_2(num=1, string:str="*"):

    for i in range(int(num)):
        print(string[0])

print("\n")
task_2(user_num2a, user_str2a)

# """

# Задание 3
print("\nЗадание 3\n"
      "Пользователь вводит с клавиатуры число. Если число больше нуля нужно вывести надпись\n"
      "«Number is positive», если меньше нуля «Number is negative», если равно нулю\n"
      "«Number is equal to zero». Если пользователь вводит число 7 программа прекращает\n"
      "свою работу и выводит на экран надпись «Good bye!»\n")

# """

user_num3a = Numbers.input_number("Type any number: ")

def task_3(num=1):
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
      "Пользователь вводит с клавиатуры числа. Программа должна подсчитывать сумму,\n"
      "максимум и минимум, введенных чисел. Когда пользователь вводит число 7 программа\n"
      "прекращает свою работу и выводит на экран надпись «Good bye!»\n")

# """
user_list4a = Numbers.input_list("Type numbers(separated by space): ")

def task_4(*args):
    total = 0
    processed = []
    has_seven = False

    for num in args:
        if num == 7:
            has_seven = True
            break
        total += num
        processed.append(num)

    bye = "\nGood bye!" if has_seven else ""

    return (
        (f"\nTotal of {tuple(processed)} = {total}\n"
         + f"{min(processed)} is minimal number\n"
         + f"{max(processed)} is maximal number"
         + bye)
        if processed else "Good bye!"
    )


print(task_4(*user_list4a))

# """

