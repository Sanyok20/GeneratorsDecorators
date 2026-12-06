def fibonacci_range(start, end):
    a = 0
    b = 1
    while a <= end:
        if a >= start:
            yield a
        next_val = a + b
        a = b
        b = next_val

print(list(fibonacci_range(0, 55)))

def sum_lists(first_list, second_list):
    max_len = max(len(first_list), len(second_list))
    for i in range(max_len):
        if i < len(first_list):
            val1 = first_list[i]
        else:
            val1 = 0

        if i < len(second_list):
            val2 = second_list[i]
        else:
            val2 = 0

        yield val1 + val2

list1 = [1, 3, 4, 2]
list2 = [8, 3, 5, 9]
print(list(sum_lists(list1, list2)))

def to_square(x):
    return x ** 2

def to_cube(x):
    return x ** 3

def calculate(list_to_work, function_to_call):
    result = []
    for item in list_to_work:
        result.append(function_to_call(item))
    return result

numbers = [1, 2, 3, 4, 5]
print("Квадрат : ", calculate(numbers, to_square))
print("Куб : ", calculate(numbers, to_cube))

def format_for_organization(organization_name, report_type="standard"):
    def decorator(func):
        def wrapper(*args, **kwargs):
            report_data = func(*args, **kwargs)
            profit = report_data["income"] - report_data["expenses"]
            if report_type == "tax":
                return (
                    f"Фінансовий звіт ({organization_name})\n"
                    f"Доходи : {report_data['income']} грн | "
                    f"Витрати : {report_data['expenses']} грн | "
                    f"Прибуток : {profit} грн"
                )
            elif report_type == "ministry":
                return (
                    f"Фінансова звітність для {organization_name}:\n"
                    f"  - Загальний дохід : {report_data['income']} грн\n"
                    f"  - Загальні витрати : {report_data['expenses']} грн\n"
                    f"  - Чистий прибуток : {profit} грн"
                )
            else:
                return (
                    f"{organization_name} : дохід {report_data['income']}, "
                    f"витрати {report_data['expenses']}, прибуток {profit}."
                )
        return wrapper
    return decorator

@format_for_organization("Податкова служба", "tax")
def get_tax_report():
    return {"income": 500000, "expenses": 320000}

@format_for_organization("Міністерство фінансів", "ministry")
def get_ministry_report():
    return {"income": 500000, "expenses": 320000}

@format_for_organization("Державна статистика", "standard")
def get_statistics_report():
    return {"income": 500000, "expenses": 320000}

print(get_tax_report())
print(get_ministry_report())
print(get_statistics_report())