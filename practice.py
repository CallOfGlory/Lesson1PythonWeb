def count_digits(n):
    return len(str(abs(n)))


def count_words(text):
    text = text.replace(',', '').replace('.', '')
    words = text.lower().split()
    result = {}
    for word in words:
        result[word] = result.get(word, 0) + 1
    return result


def filter_and_square(numbers):
    even = list(filter(lambda x: x % 2 == 0, numbers))
    return list(map(lambda x: x ** 2, even))


def process_students(students):
    for student, grades in students.items():
        avg = sum(grades) / len(grades)
        print(f"{student}: {avg:.2f}")
    
    best_student = max(students, key=lambda s: max(students[s]))
    print(f"Best student: {best_student}")


def count_chars(text):
    result = {}
    for char in text:
        result[char] = result.get(char, 0) + 1
    return result


def extract_numbers(data):
    return tuple(item for item in data if isinstance(item, (int, float)))


def sort_by_length(strings):
    return sorted(strings, key=len)


def sort_employees(employees):
    return sorted(employees, key=lambda e: e['salary'])


max_num = lambda a, b: a if a > b else b


def unique_elements(lst):
    return set(lst)


def sum_squares():
    squares = {x: x ** 2 for x in range(1, 11)}
    return sum(squares.values())


def filter_numbers(numbers):
    return list(filter(lambda x: x > 10 and x % 2 == 0, numbers))


def sum_tuple(numbers):
    return sum(numbers)


is_positive = lambda x: x > 0


def older_than(people, age):
    return [name for name, a in people.items() if a > age]


def min_max_tuple(numbers):
    return min(numbers), max(numbers)


def divisible_by_3(numbers):
    return list(filter(lambda x: x % 3 == 0, numbers))


def string_to_tuples(text):
    return [(char, i) for i, char in enumerate(text)]


def divisible_generator(limit):
    for i in range(1, limit + 1):
        if i % 3 == 0 or i % 5 == 0:
            yield i


def limit_calls(n):
    count = {'value': 0}
    
    def wrapper(func):
        def inner(*args):
            if count['value'] >= n:
                raise Exception("Limit exceeded")
            count['value'] += 1
            return func(*args)
        return inner
    return wrapper


def create_checker(lst):
    def check(num):
        return num in lst
    return check


def create_formatter(template):
    def format_string(**kwargs):
        return template.format(**kwargs)
    return format_string


if __name__ == "__main__":
    print("1.", count_digits(12345))
    
    print("2.", count_words("Hello, world. Hello Python!"))
    
    print("3.", filter_and_square([1, 2, 3, 4, 5, 6]))
    
    students = {
        "Alice": [85, 90, 78],
        "Bob": [92, 88, 95],
        "Charlie": [70, 75, 80]
    }
    print("4.")
    process_students(students)
    
    print("5.", count_chars("hello"))
    
    data = ("abc", 10, 20.5, "xyz", 30)
    print("6.", extract_numbers(data))
    
    strings = ["python", "is", "awesome", "a"]
    print("7.", sort_by_length(strings))
    
    employees = [
        {"name": "Alice", "position": "Dev", "salary": 5000},
        {"name": "Bob", "position": "Manager", "salary": 7000}
    ]
    print("8.", sort_employees(employees))
    
    print("9.", max_num(5, 10))
    
    print("10.", unique_elements([1, 2, 2, 3, 3, 3]))
    
    print("11.", sum_squares())
    
    print("12.", filter_numbers([5, 12, 15, 20, 8, 22]))
    
    numbers_tuple = (10, 20, 30, 40, 50)
    print("13.", sum_tuple(numbers_tuple))
    
    print("14.", is_positive(5), is_positive(-3))
    
    people = {"Alice": 25, "Bob": 35, "Charlie": 45}
    print("15.", older_than(people, 30))
    
    print("16.", min_max_tuple((10, 50, 30, 20)))
    
    print("17.", divisible_by_3([1, 3, 5, 6, 9, 10, 12]))
    
    print("18.", string_to_tuples("abc"))
    
    print("19.", list(divisible_generator(20)))
    
    @limit_calls(2)
    def test_func():
        return "called"
    
    print("20.")
    print(test_func())
    print(test_func())
    try:
        print(test_func())
    except Exception as e:
        print(f"Error: {e}")
    
    checker = create_checker([1, 2, 3, 4, 5])
    print("21.", checker(3), checker(10))
    
    formatter = create_formatter("Hello, {name}! You are {age} years old.")
    print("22.", formatter(name="Alice", age=25))
