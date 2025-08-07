first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
operation = input("Enter an operator (+, -, /, *): ")

if operation == "+":
    result = first_number + second_number
    print(f"{first_number} + {second_number} = {result}")

elif operation == "-":
    result = first_number - second_number
    print(f"{first_number} - {second_number} = {result}")


elif operation == "/":
    result = first_number / second_number
    print(f"{first_number} / {second_number} = {result}")

elif operation == "*":
    result = first_number * second_number
    print(f"{first_number} * {second_number} = {result}")

else:
    print("Invalid input!")