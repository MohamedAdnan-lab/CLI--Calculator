print("CLI Calculator")

print("1- Add")
print("2- Subtract")
print("3- Multiply")
print("4- Divide")

choice = input("Enter choice: ")
print(f"You selected: {choice}")

if choice == "1":
    print("Addition selected")

elif choice == "2":
    print("Subtraction selected")

elif choice == "3":
    print("Multiplication selected")

elif choice == "4":
    print("Division selected")

else:
    print("Invalid choice")