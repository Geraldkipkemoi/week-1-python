# Ask user for two numbers
num1 = float(input("6.5 "))
num2 = float(input("3.1"))
print(f"Numbers are: {num1} and {num2}")

# Ask user for operation
operation = input("Enter an operation (+, -, *, /): ")
print(f"{num1} + {num2} = {operation}")

# Perform calculation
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