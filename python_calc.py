import tkinter as tk
import time as tm
import os

# Function definitions
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Cannot divide by zero"
def square(x): return x * x
def cube(x): return x ** 3
def exponent(x, y): return x ** y

# Main loop
while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nWelcome to the Calculator!!")
    print("---------------------------")
    print("Option 1: Add")
    print("Option 2: Subtract")
    print("Option 3: Multiply")
    print("Option 4: Divide")
    print("Option 5: Square")
    print("Option 6: Cube")
    print("Option 7: Exponent")
    print("Option 0: Exit")

    choice = input("Enter Choice (0-7): ")

    if choice == '0':
        print("\nGoodbye!!\n")
        tm.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        break  # Exit the loop instead of using exit()

    # Single number operations
    if choice in ['5', '6']:
        try:
            num = float(input("Enter Number: "))
            if choice == '5':
                print("\nResult:", square(num))
            elif choice == '6':
                print("\nResult:", cube(num))
        except ValueError:
            print("Invalid input. Please enter a number.")
        tm.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        continue  # Skip rest of the loop and show the menu again

    # Two number operations
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Please use numbers only.")
        tm.sleep(2)
        continue

    if choice == '1':
        print("\nResult:", add(num1, num2))
    elif choice == '2':
        print("\nResult:", subtract(num1, num2))
    elif choice == '3':
        print("\nResult:", multiply(num1, num2))
    elif choice == '4':
        print("\nResult:", divide(num1, num2))
    elif choice == '7':
        print("\nResult:", exponent(num1, num2))
    else:
        print("Incorrect option. Please choose again.")

    tm.sleep(2)
    os.system('cls' if os.name == 'nt' else 'clear')