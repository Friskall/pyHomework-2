from objects import Strings
import re

test_message = '''Задание 5
Пользователь вводит с клавиатуры строку, слово для поиска, слово для замены. 
Произведите в строке замену одного слова на другое. 
Полученную строку отобразите на экране.'''
print(test_message)
print("\n"
      "Message is text above ⬆️\n")

def task_5(message:str, word_search:str, word_replace:str) -> str:
    print("Replaced message is below ⬇️\n")
    return re.sub(word_search, word_replace, message, flags=re.I)

print(task_5(
    test_message,
    Strings.input_string("Enter the word to replace\n> "),
    Strings.input_string("Enter the word for replaced\n> ")
))
