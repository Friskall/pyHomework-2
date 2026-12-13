from objects import Numbers

# Задача №1
print("""Задача №5.
В конце мая фирма формирует отчет по заработной плате 12 сотрудников 
за весенний квартал. Написать программу, которая будет запрашивать сумму 
заработной платы каждого сотрудника за Март, Апрель и Май. Необходимо определить:
• выплату по каждому сотруднику за квартал;
• общую выплату по всем сотрудникам за квартал.\n""")

months = (
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
)

workers = (
    "Alice", "Bob", "Charlie", "David",
    "Eve", "Frank", "Grace", "Hannah",
    "Ivan", "Jack", "Kathy", "Liam"
)

def task_5(workers_list, target_months):
    report = {}
    total_company_payment = 0

    for worker in workers_list:
        worker_data = {}
        worker_total = 0

        for month in target_months:
            salary = Numbers.random_range(70000, 180000, 500)
            worker_data[month] = salary
            worker_total += salary

        worker_data["Total"] = worker_total
        report[worker] = worker_data
        total_company_payment += worker_total

    lines = ["Report:\n"]
    month_col_width = max(len(m) for m in target_months) + 2
    mid_idx = len(target_months) // 2

    for worker, data in report.items():
        for i, month in enumerate(target_months):
            left_col = f"{worker}:" if i == mid_idx else ""
            salary_str = f"{data[month]}p"

            if i == mid_idx:
                lines.append(f"{left_col:<10}{month + ':':<{month_col_width}}{salary_str:<8} Total: {data['Total']}p")
            else:
                lines.append(f"{left_col:<10}{month + ':':<{month_col_width}}{salary_str}")
        lines.append("")

    lines.append(f"Total company payment for {', '.join(target_months)}: {total_company_payment:,}p")
    return "\n".join(lines)


print(task_5(workers, months[2:5]))

