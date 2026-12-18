
def task_6(random_list1: list, random_list2: list) -> str:
    total = random_list1 + random_list2
    unique_1 = [i for idx, i in enumerate(random_list1) if i not in random_list2 and i not in random_list1[:idx]]
    unique_2 = [i for idx, i in enumerate(random_list2) if i not in random_list1 and i not in random_list2[:idx]]

    return (f"Total: {total}\n"
            f"No repeat: {[i for idx, i in enumerate(total) if i not in total[:idx]]}\n"
            f"Common: {[i for idx, i in enumerate(random_list1) if i in random_list2 and i not in random_list1[:idx]]}\n"
            f"Unique total: {unique_1 + unique_2}\n"
            f"min/max {[min(random_list1), max(random_list1),min(random_list2), max(random_list2)]}")

test_random_list = [random.randint(-100, 100) for _ in range(30)]
