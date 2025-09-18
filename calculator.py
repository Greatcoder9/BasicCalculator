# Basic Calculator Program

# user inputs number here
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# this is the type operation he wants to perform
operation = input("Enter operation (+, -, *, /): ")

#  he will Perform calculation based on the chosen operation
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid operation! Please enter +, -, * or /.")
