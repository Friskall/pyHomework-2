import random


print('''Задание 1
Два списка целых заполняются случайными числами.
Необходимо:
■ Сформировать третий список, содержащий элементы обоих списков;
■ Сформировать третий список, содержащий элементы обоих списков без повторений;
■ Сформировать третий список, содержащий элементы общие для двух списков;
■ Сформировать третий список, содержащий только уникальные элементы каждого из списков;
■ Сформировать третий список, содержащий только минимальное и максимальное значение каждого из списков.''')



def task_6(random_list1: list, random_list2: list) -> str:
    total = random_list1 + random_list2
    unique_1 = [i for idx, i in enumerate(random_list1) if i not in random_list2 and i not in random_list1[:idx]]
    unique_2 = [i for idx, i in enumerate(random_list2) if i not in random_list1 and i not in random_list2[:idx]]

    return (f"Total: {total}\n"
            f"No repeat: {[i for idx, i in enumerate(total) if i not in total[:idx]]}\n"
            f"Common: {[i for idx, i in enumerate(random_list1) if i in random_list2 and i not in random_list1[:idx]]}\n"
            f"Unique total: {unique_1 + unique_2}\n"
            f"min/max {[min(random_list1), max(random_list1),min(random_list2), max(random_list2)]}")

test_random_list = [random.randint(-20, 20) for _ in range(30)]
print(f"\nlist №1\n> {test_random_list[0:10]}\n"
      f"list №2\n> {test_random_list[10:20]}\n")
print(task_6(test_random_list[0:10], test_random_list[10:20]))