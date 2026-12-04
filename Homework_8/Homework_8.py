from objects import Numbers

# Задание 1
# Показать на экран все простые числа в диапазоне,
# указанном пользователем. Число называется простым,
# если оно делится без остатка только на себя и на единицу.
# Например, три — это простое число, а четыре нет.

def task_1(num1=int, num2=int):
    list = [num1, num2] if num1 > num2 else [num2,num1]
    count = 0
    for num in list:
        for i in range(1, num):
            if num % i == 0:
                count += 1

    return f"{count} simple numbers in range {num1} - {num2}"

print(task_1(Numbers.valid_number("Enter num1: "), Numbers.valid_number("Eter num2: ")))

# Задание 2
# Показать на экране таблицу умножения для всех чисел
# от 1 до 10.
print("\n")

def task_2():
    for a in range(1, 10):
        for b in range (1, 10):
            print(f"{a} * {b} = {a*b}")

task_2()

#Задание 3
# Показать на экран таблицу умножения в диапазоне,
# указанном пользователем.
print("\n")

def task_3(num1, num2):
    for a in range(1,10):
        print(f"{num1} * {a} = {num1*a}", end="    ")
    print("\n")
    for b in range(1,10):
        print(f"{num2} * {b} = {num2*b}", end="    ")

task_3(3,5)
