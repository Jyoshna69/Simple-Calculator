print("*" * 20)
print("Simple Calculator")
print("*" * 20)
while True:
    print("\nSelect any operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Floor division")
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 7:
        print("Thank you for using the calculator!")
        break
    elif choice >= 1 and choice <= 6:
        num1 = int(input("Enter the value of number1: "))
        num2 = int(input("Enter the value of number2: "))
        if choice == 1:
            print("Addition of num1 and num2:", num1 + num2)
        elif choice == 2:
            print("Subtraction of num1 and num2:", num1 - num2)
        elif choice == 3:
            print("Multiplication of num1 and num2:", num1 * num2)
        elif choice == 4:
            if num2 != 0:
                print("Division of num1 and num2:", num1 / num2)
            else:
                print("Division by zero is not possible")
        elif choice == 5:
            if num2 != 0:
                print("Modulus of num1 and num2:", num1 % num2)
            else:
                print("Modulus by zero is not possible")
        elif choice == 6:
            if num2 != 0:
                print("Floor division of num1 and num2:", num1 // num2)
            else:
                print("Floor division by zero is not possible")
    else:
        print("Invalid choice! Please select between 1 and 7.")