import os
import sys
import json
#test
def greet(name):
    message = "Hello, " + name + "! Welcome to GitHub Actions."
    print(message)
    return message

def add_numbers(a, b):
    result = a + b
    return result

def find_max(numbers):
    if len(numbers) == 0:
        return None
    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val

if __name__ == "__main__":
    greet("Vaibhav")
    print(add_numbers(5, 10))
    print(find_max([3, 7, 2, 9, 1]))
