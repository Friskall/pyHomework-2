from objects import Numbers

# Задание 1
print(
    "Задание 1\n"
    "Напишите программу, которая запрашивает два\n"
    "целых числа x и y, после чего вычисляет и выводит\n"
    "значение x в степени y.\n"
)

user_num_a1=Numbers.input_number("Enter number #1: ")
user_num_a2=Numbers.input_number("Enter number #2: ")

def task_1(num1, num2):
    num1 = int(num1)
    num2 = int(num2)
    return f"{num1}^{num2} = {num1**num2}"

print()
print(task_1(user_num_a1, user_num_a2))
print()

# Задание 2
print(
    "Задание 2\n"
    "Подсчитать количество целых чисел в диапазоне от\n"
    "100 до 999 у которых есть две одинаковые цифры.\n"
)

def task_2(num1, num2, target=1):
    count = 0
    result = []
    for num in range(num1, num2 + 1):
        s = str(num)
        if target == 1:
            all_different = True
            for i in range(len(s)):
                for j in range(i + 1, len(s)):
                    if s[i] == s[j]:
                        all_different = False
                        break
                if not all_different:
                    break
            if all_different:
                count += 1
                result.append(num)
        else:
            for i in range(len(s)):
                same_digits = 0
                for j in range(len(s)):
                    if s[i] == s[j]:
                        same_digits += 1
                if same_digits >= target:
                    count += 1
                    result.append(num)
                    break

    desc = "all unique digits" if target == 1 else f"{target} identical digits"
    return (f"Total numbers with {desc}: {count}\n"
            f"These numbers are: {result}")

print(task_2(100,999,2))
print()

# Задание 3
print(
    "Задание 3\n"
    "Подсчитать количество целых чисел в диапазоне от\n"
    "100 до 9999 у которых все цифры разные.\n"
)


print(task_2(100,9999,1))
print()

# Задание 4
print(
    "Задание 4\n"
    "Пользователь вводит любое целое число. Необходимо\n"
    "из этого целого числа удалить все цифры 3 и 6 и\n"
    "вывести обратно на экран.\n"
)

user_num_a4=Numbers.input_number("Enter number #1: ")

def task_4(num:int=1):
    result = ""
    num = int(num)
    for i in str(num):
        if i not in "36":
            result += i

    return int(result) if result.lstrip("-").isdigit() else 0

print(task_4(user_num_a4))

