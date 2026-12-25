"""
PYTHON LEARNING NOTES  PART 1
Topics covered: Python fundamentals and Lists
Beginner-friendly examples for running in VS Code.


"""


# 1. PRINTING OUTPUT


print("Hello, Python!")

# sep changes the separator between multiple values.
print("Python", "is", "fun", sep=" - ")

# end changes what is printed at the end.
print("Hello", end=" ")
print("Buddy!")



# 2. VARIABLES


name = "Alex"
age = 25
height = 5.8
is_learning = True

print(name)
print(age)
print(height)
print(is_learning)



# 3. BASIC DATA TYPES

integer_value = 10
float_value = 10.5
string_value = "Python"
boolean_value = True

print(type(integer_value))
print(type(float_value))
print(type(string_value))
print(type(boolean_value))



# 4. TYPE CONVERSION


number_text = "100"
converted_integer = int(number_text)

decimal_text = "12.5"
converted_float = float(decimal_text)

number = 500
converted_string = str(number)

print(converted_integer, type(converted_integer))
print(converted_float, type(converted_float))
print(converted_string, type(converted_string))



# 5. USER INPUT


# input() always returns a string.
# Uncomment these lines when you want to practise interactive input.
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print("Hello,", user_name)
# print("Next year you will be", user_age + 1)



# 6. COMMENTS AND INDENTATION


# This is a single-line comment.
# Indentation (spaces at the beginning of a line) groups code.
if True:
    print("This line is inside the if block.")



# 7. OPERATORS


# Arithmetic operators
a = 10
b = 3

print(a + b)   # Addition
print(a - b)   # Subtraction
print(a * b)   # Multiplication
print(a / b)   # Division
print(a // b)  # Floor division
print(a % b)   # Modulus (remainder)
print(a ** b)  # Exponentiation

# Comparison operators
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Logical operators
print(a > 5 and b < 5)
print(a > 5 or b > 5)
print(not (a > 5))

# Assignment operators
value = 10
value += 5
print(value)
value -= 2
print(value)
value *= 2
print(value)
value /= 2
print(value)

# Bitwise operators
x = 5   # Binary: 0101
y = 3   # Binary: 0011

print(x & y)   # AND
print(x | y)   # OR
print(x ^ y)   # XOR
print(~x)      # NOT
print(x << 1)  # Left shift
print(x >> 1)  # Right shift



# 8. CREATING LISTS


fruits = ["apple", "banana", "mango"]
numbers = [10, 20, 30, 40]
mixed = ["Alex", 25, 5.8, True]
empty_list = []

print(fruits)
print(numbers)
print(mixed)
print(empty_list)



# 9. LIST INDEXING


fruits = ["apple", "banana", "mango", "orange"]

# Positive indexing starts at 0.
print(fruits[0])
print(fruits[1])

# Negative indexing starts from the end.
print(fruits[-1])
print(fruits[-2])



# 10. UPDATING LIST ELEMENTS


fruits = ["apple", "banana", "mango"]
fruits[1] = "orange"

print(fruits)



# 11. LIST METHODS


# append(): adds one item at the end.
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)

# extend(): adds all items from another iterable.
numbers = [1, 2]
numbers.extend([3, 4])
print(numbers)

# insert(): adds an item at a chosen index.
numbers = [10, 30]
numbers.insert(1, 20)
print(numbers)

# remove(): removes the first matching value.
numbers = [10, 20, 30, 20]
numbers.remove(20)
print(numbers)

# pop(): removes and returns an item; default is the last item.
numbers = [10, 20, 30]
removed_item = numbers.pop()
print(removed_item)
print(numbers)

# pop(index): removes the item at a chosen index.
numbers = [10, 20, 30]
removed_item = numbers.pop(1)
print(removed_item)
print(numbers)

# clear(): removes all items.
numbers = [1, 2, 3]
numbers.clear()
print(numbers)

# index(): returns the index of the first matching value.
numbers = [10, 20, 30, 20]
print(numbers.index(20))

# count(): counts how many times a value appears.
print(numbers.count(20))

# sort(): sorts the original list in place.
numbers = [4, 1, 3, 2]
numbers.sort()
print(numbers)

# sort(reverse=True): sorts in descending order.
numbers.sort(reverse=True)
print(numbers)

# reverse(): reverses the original list in place.
numbers = [1, 2, 3]
numbers.reverse()
print(numbers)

# copy(): creates a shallow copy.
original = [10, 20, 30]
copied = original.copy()
print(copied)



# 12. THE del KEYWORD


numbers = [10, 20, 30, 40]

del numbers[1]       # Delete an item by index.
print(numbers)

del numbers[0:2]     # Delete a slice.
print(numbers)

del numbers          # Delete the variable itself.



# 13. len() BUILT-IN FUNCTION


fruits = ["apple", "banana", "mango"]
print(len(fruits))



# 14. LIST SLICING


numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])    # Index 1 up to, but not including, 4.
print(numbers[:3])     # From the beginning.
print(numbers[2:])     # From index 2 to the end.
print(numbers[:])      # A shallow copy of the list.
print(numbers[::2])    # Every second item.
print(numbers[1::2])   # Every second item, starting at index 1.
print(numbers[::-1])   # Reverse order.
print(numbers[4:1:-1]) # Backwards from index 4, stopping before 1.



# 15. LIST OPERATIONS


# Concatenation: join lists with +
first = [1, 2]
second = [3, 4]
print(first + second)

# Repetition: repeat a list with *
print([1, 2] * 3)

# Membership
fruits = ["apple", "banana", "mango"]
print("apple" in fruits)
print("orange" not in fruits)

# Iteration
for fruit in fruits:
    print(fruit)

# Maximum, minimum, and sum (for numeric lists)
numbers = [10, 20, 30, 40]
print(max(numbers))
print(min(numbers))
print(sum(numbers))

# List comparisons
print([1, 2, 3] == [1, 2, 3])
print([1, 2] < [1, 3])

# Checking whether a list is empty
items = []
print(len(items) == 0)
print(not items)

# Unpacking
coordinates = [10, 20, 30]
x, y, z = coordinates
print(x, y, z)

# sorted(): returns a new sorted list; original stays unchanged.
numbers = [4, 1, 3, 2]
sorted_numbers = sorted(numbers)
print(sorted_numbers)
print(numbers)

# join(): joins strings from an iterable into one string.
words = ["Python", "is", "fun"]
sentence = " ".join(words)
print(sentence)

# enumerate(): gives each item along with its index.
for index, fruit in enumerate(fruits):
    print(index, fruit)

# list(): converts an iterable to a list.
letters = list("Python")
print(letters)

# any(): True if at least one item is truthy.
values = [0, 0, 5]
print(any(values))

# all(): True if every item is truthy.
values = [1, 2, 3]
print(all(values))



# 16. NESTED LISTS


# A nested list is a list containing other lists.
numbers = [[1, 2], [3, 4], [5, 6]]
print(numbers)

students = [
    ["Alice", 85],
    ["Bob", 90],
    ["Charlie", 95]
]

# Access an entire inner list.
print(students[0])

# Access an element inside an inner list.
print(students[0][1])

# Update an element inside a nested list.
students[1][1] = 92
print(students)

# Iterate through a nested list.
for student in students:
    for value in student:
        print(value)

# A matrix is a common nested-list example.
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix[1][2])



# 17. LIST MUTABILITY AND REFERENCES


# Lists are mutable: their contents can be changed.
numbers = [10, 20, 30]
numbers[1] = 99
print(numbers)

numbers.append(40)
numbers.remove(10)
print(numbers)

# Assignment does not create a new list.
a = [1, 2, 3]
b = a
b[0] = 100

print(a)  # [100, 2, 3]
print(b)  # [100, 2, 3]

# copy() creates a shallow copy.
a = [1, 2, 3]
b = a.copy()
b[0] = 100

print(a)  # [1, 2, 3]
print(b)  # [100, 2, 3]

# Slicing also creates a shallow copy.
a = [1, 2, 3]
b = a[:]
b[0] = 100
print(a)
print(b)

# Shallow copy with a nested list:
# The outer list is new, but inner lists are shared.
a = [[1, 2], [3, 4]]
b = a.copy()
b[0][0] = 99
print(a)
print(b)

# Deep copy creates independent nested objects.
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0][0] = 99
print(a)  # [[1, 2], [3, 4]]
print(b)  # [[99, 2], [3, 4]]



# 18. LIST COMPREHENSION


# Basic syntax:
# new_list = [expression for item in iterable]

# Create squares.
numbers = [1, 2, 3, 4, 5]
squares = [num ** 2 for num in numbers]
print(squares)

# Filter items using if.
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

# Use if-else to choose the value for each item.
numbers = [1, 2, 3, 4, 5]
labels = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print(labels)

# Transform strings.
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
print(upper_names)

# Flatten a nested list using two loops.
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [num for row in matrix for num in row]
print(flattened)

# Nested list comprehension.
matrix = [[j for j in range(1, 4)] for i in range(3)]
print(matrix)


