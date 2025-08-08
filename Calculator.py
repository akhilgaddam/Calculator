# Simple Calculator Program
# Get user input for numbers and operator
number1 = input("Enter the first number: ")
operator = input("Enter the operator (+, -, *, /): ")
number2 = input("Enter the second number: ")

# Convert input strings to float for calculation
num1 = float(number1)
num2 = float(number2)

# Perform calculation based on operator
if operator == '+':
    print(num1 + num2)  # Addition
elif operator == '-':
    print(num1 - num2)  # Subtraction
elif operator == '*':
    print(num1 * num2)  # Multiplication
elif operator == '/':
    if num2 != 0:
        print(num1 / num2)  # Division
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator. Please use +, -, *, or /.")
