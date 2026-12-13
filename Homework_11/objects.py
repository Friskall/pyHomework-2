import random


# -----------------------------Class Numbers-----------------------------
class Numbers:

    def __init__(self, number):
        self.number = number

    def __str__(self):
        return str(self.number)

    @property
    def number(self):
        return self._number

    @number.setter
    def number(self, value: int | float):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Error! Type a valid number")
        self._number = value

    @classmethod
    def input_number(cls, message: str) -> int | float:
        while True:
            try:
                try:
                    user_float = float(input(message))
                except ValueError:
                    raise ValueError("Error! Type a valid number")

                user_num = int(user_float) if user_float.is_integer() else user_float
                obj = cls(user_num)
                return obj.number
            except ValueError as err:
                print(err)

    @classmethod
    def input_list(cls, message: str) -> list[int | float]:
        while True:
            item_list = input(message).split()
            result = []

            for item in item_list:
                try:
                    item_float = float(item)
                    item_num = int(item_float) if item_float.is_integer() else item_float
                    obj = cls(item_num)
                    result.append(obj.number)
                except ValueError:
                    continue

            if not result:
                print("Error! No valid numbers found.")
                continue

            return result

    @staticmethod
    def random_number(low, high) -> int:
        number = random.randint(low, high)
        return number

    @staticmethod
    def random_range(low, high, step) -> int:
        number = random.randrange(low, high, step)
        return number

class PositiveNumbers(Numbers):

    @Numbers.number.setter
    def number(self, value: int | float):
        Numbers.number.fset(self, value)
        if value <= 0:
            raise ValueError("Error! Number must be positive")


"""
num1 = Numbers(5)
num2 = Numbers.input_number("Type number #1: ")
num1pos = PositiveNumbers(5)
num2pos = PositiveNumbers.input_number("Type number #2: ")
num3rand = Numbers.random_number(0,20)
num4list = Numbers.input_list("Type numbers: ")
"""


# -----------------------------Class Strings-----------------------------
class Strings:

    def __init__(self, string: str):
        self.string = string

    def __str__(self):
        return self.string

    @property
    def string(self):
        return self._string

    @string.setter
    def string(self, value: str):
        cleaned_value = str(value).strip()
        if cleaned_value == "":
            raise ValueError("Error! Input cannot be empty")
        if cleaned_value.isdigit():
            raise ValueError("Error! Input can't contain only digits")
        self._string = cleaned_value

    @staticmethod
    def input_string(message: str) -> str:
        while True:
            user_input = input(message)
            try:
                obj = Strings(user_input)
                return str(obj)
            except ValueError as err:
                print(err)


"""
user_input1 = Strings.valid_string("Enter a string: ")
user_input2 = Strings("String")
"""
