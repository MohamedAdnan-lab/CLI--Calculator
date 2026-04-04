print("CLI Calculator")

while True:

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    operation = input("Enter choice (+, -, *, /): ")

    if operation == "+":
        print("Addition selected")
        add = num1 + num2
        print(f"Result: {add}")

    elif operation == "-":
        print("Subtraction selected")
        subtract = num1 - num2
        print(f"Result: {subtract}")

    elif operation == "*":
        print("Multiplication selected")
        multiply = num1 * num2
        print(f"Result: {multiply}")

    elif operation == "/":
        print("Division selected")
        if num1 and num2 != 0:
            divide = num1 / num2
            print(f"Result: {divide}")
        else:
            print("Cannot divide by zero")

    else:
        print("Invalid choice")