numbers = input(("Enter a list of even numbers: ")).split()
numbers = [int(num) for num in numbers]
even = sum(1 for num in numbers if num % 2 == 0)
odd = sum(1 for num in numbers if num % 2 != 0)
print(f"Amount of even numbers: {even}")
print(f"Amount of odd numbers: {odd}")

numbers1 = input("Enter a list of numbers: ").split()
numbers1 = [int(num) for num in numbers1]
if numbers1:
    maximum = minimum = numbers1[0]
    for num in numbers1[1:]:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    print(f"Maximum value: {maximum}")
    print(f"Minimum value: {minimum}")
else:
    print("Something is wrong. Try again.")

import random

numbers2 = [random.randint(-100, 100) for _ in range(20)]  
min_positive = min((num for num in numbers2 if num > 0), default=None)
max_negative = max((num for num in numbers2 if num < 0), default=None)
negative_count = sum(1 for num in numbers2 if num < 0)
positive_count = sum(1 for num in numbers2 if num > 0)
zerocount = numbers2.count(0)
print(f"List: {numbers2}")
print(f"Minimum positive element: {min_positive}")
print(f"Maximum negative element: {max_negative}")
print(f"Count of negative elements: {negative_count}")
print(f"Count of positive elements: {positive_count}")
print(f"Count of zeros: {zerocount}")

numbers3 = input("Enter a list of numbers: ").split()
numbers3 = [int(num1) for num1 in numbers3]
somenum = int(input("Enter some number: "))
filtered = [num1 for num1 in numbers3 if num1 >= somenum]
print(f"Initial list: {numbers3}")
print(f"Filtered list: {filtered}")

expression = input("Enter an arithmetic expression (for example, 23+12 etc.): ")
parts = expression.split()
if len(parts) != 3:
    print("Error! The expression must be in the format: number operator number.")
else:
    num1 = float(parts[0])
    operation = parts[1]
    num2 = float(parts[2])
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error! Division by zero is not allowed."
    else:
        result = "Error! Unknown operation."
    print(f"Result: {result}")