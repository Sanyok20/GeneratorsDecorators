import time

def get_odd_numbers(start, end):
    for i in range(start, end + 1):
        if i % 2 != 0:
            yield i

print(list(get_odd_numbers(1, 15)))

def get_outside_range(numbers, start, end):
    for num in numbers:
        if num < start or num > end:
            yield num

my_list = [3, 10, 15, 22, 2, 8, 30, 12]
print(list(get_outside_range(my_list, 5, 20)))

def horizontal_line(symbol):
    print(symbol * 10)

def vertical_line(symbol):
    for i in range(5):
        print(symbol)

def show_line(symbol, function_to_call):
    function_to_call(symbol)

show_line("*", horizontal_line)
show_line("#", vertical_line)

def timer_decorator(func):
    def wrapper():
        start_time = time.time()
        res = func()
        end_time = time.time()
        print(f"Час : {end_time - start_time} секунд")
        return res
    return wrapper

@timer_decorator
def get_even_numbers():
    evens = []
    for i in range(0, 100001):
        if i % 2 == 0:
            evens.append(i)
    return evens

print(get_even_numbers())

def timer_decorator_range(func):
    def wrapper(start, end):
        start_time = time.time()
        res = func(start, end)
        end_time = time.time()
        print(f"Час : {end_time - start_time} секунд")
        return res
    return wrapper

@timer_decorator_range
def get_even_in_range(start, end):
    evens = []
    for i in range(start, end + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens

print(get_even_in_range(10, 100))
