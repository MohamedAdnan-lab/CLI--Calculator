print("CLI Calculator")

while True:

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    operation = input("Enter choice (+, -, *, /): ")

    if operation == "+":
        print("Addition selected")
        result = num1 + num2

    elif operation == "-":
        print("Subtraction selected")
        result = num1 - num2

    elif operation == "*":
        print("Multiplication selected")
        result = num1 * num2

    elif operation == "/":
        print("Division selected")
        if num1 and num2 != 0:
            result = num1 / num2
        else:
            print("Cannot divide by zero")

    else:
        print("Invalid choice")
        exit()
    
    print(f"Result: {result}")