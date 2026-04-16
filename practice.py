# Python Practice Script for Beginners
# This script covers basic Python concepts

# 1. Printing
print("Hello, World!")
print("Welcome to Python practice!")

# 2. Variables and Data Types
name = "Python Learner"
age = 25
height = 5.9
is_student = True

print(f"My name is {name}, I am {age} years old, {height} feet tall, and it is {is_student} that I am a student.")

# 3. Lists
fruits = ["apple", "banana", "cherry"]
print("My favorite fruits are:", fruits)

# Adding to list
fruits.append("orange")
print("After adding orange:", fruits)

# 4. Loops
print("Counting from 1 to 5:")
for i in range(1, 6):
    print(i)

print("Fruits in my list:")
for fruit in fruits:
    print(f"- {fruit}")

# 5. Conditional Statements
number = 10
if number > 5:
    print(f"{number} is greater than 5")
elif number == 5:
    print(f"{number} is equal to 5")
else:
    print(f"{number} is less than 5")

# 6. Functions
def greet(person):
    return f"Hello, {person}!"

greeting = greet("New Python User")
print(greeting)

# 7. Input from user
# Uncomment the lines below to try user input
# user_name = input("What's your name? ")
# print(greet(user_name))

print("Practice complete! Try modifying this code to learn more.")