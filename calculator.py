print("CLI Calculator")

while True:

    print("\n1- Add")
    print("2- Subtract")
    print("3- Multiply")
    print("4- Divide")

    choice = input("Enter choice: ")
    print(f"You selected: {choice}")

    if choice == "1":
        print("Addition selected")
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        add = num1 + num2
        print(f"Result: {add}")

    elif choice == "2":
        print("Subtraction selected")

    elif choice == "3":
        print("Multiplication selected")

    elif choice == "4":
        print("Division selected")

    else:
        print("Invalid choice")