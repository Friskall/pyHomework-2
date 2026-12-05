from objects import Numbers

# Задание 1
# Показать на экран все простые числа в диапазоне,
# указанном пользователем. Число называется простым,
# если оно делится без остатка только на себя и на единицу.
# Например, три — это простое число, а четыре нет.

def task_1(num1:int, num2:int):
    count = 0
    res = ""
    for i in range(num1 if num1 < num2 else num2, num2+1 if num1 < num2 else num1+1):
        if i < 2:
            continue
        for num in range(2, i):
            if i % num == 0:
                break
        else:
            count += 1
            res += str(i) + ", "
    return f"{count} simple numbers in range {num1} - {num2} : {res.rstrip(', ')} "

print(task_1(Numbers.valid_number("Enter num1: "), Numbers.valid_number("Eter num2: ")))

# Задание 2
# Показать на экране таблицу умножения для всех чисел
# от 1 до 10.
print(f"\n{'*'*86}")

def task_2():
    for a in range(1, 10):
        print("\n")
        for b in range (1, 10):
            print(f"{a}*{b}={a * b:<6}", end="")
task_2()

#Задание 3
# Показать на экран таблицу умножения в диапазоне,
# указанном пользователем.
print(f"\n\n\n{'*'*86}\n")

def task_3(num1, num2):
    for a in range(1,10):
        print(f"{num1}*{a}={num1*a:<6}", end="")
    print("\n")
    for b in range(1,10):
        print(f"{num2}*{b}={num2*b:<6}", end="")

task_3(3,5)
