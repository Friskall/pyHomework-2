# Пользователь с клавиатуры вводит количество часов. Если полученное значение находится в диапазоне от 0 до 6 нужно
# вывести надпись Good Night, если в диапазоне от 6 до 13 Good Morning, если в диапазоне от 13 до 17 Good Day,
# если в диапазоне от 17 до 0 Good Evening. Верхняя граница диапазона не включается.
# Например, число 6 относится к 6 до 13

def greetings(num):
    if num >= 0 and num < 6:
        return "Good Night"
    elif num >= 6 and num < 13:
        return "Good Good Morning"
    elif num >= 13 and num < 17:
        return "Good Day"
    else:
        return "Good Evening"


while True:
    try:
        user_input = int(input("Введите который час: "))
        if user_input < 0 or user_input > 24:
            print("Введите время от 0 до 24: ")
            continue
        break
    except ValueError:
        print("Ошибка! Введите число")

print(greetings(user_input))