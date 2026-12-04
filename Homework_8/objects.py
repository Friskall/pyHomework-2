import random

# -----------------------------Class Numbers-----------------------------
class Numbers:

    def __init__(self,number):
        self.number = number

    @staticmethod
    def valid_number(message):
        while True:
            try:
                number = int(input(message))
                return  number
            except ValueError:
                print("Error! Type a valid number")

    @staticmethod
    def pos_number(message):
        while True:
            try:
                number = int(input(message))
                if number < 0:
                    print("Number should be positive")
                    continue
                else:
                    return  number
            except ValueError:
                print("Error! Type a valid number")

    @staticmethod
    def random_number(start, end):
        return random.randint(start, end)
"""
num1 = Numbers.valid_number("Type number #1: ")
num2 = Numbers.pos_number("Type number #2: ")
num3 = Numbers.random_number(0,20)
"""