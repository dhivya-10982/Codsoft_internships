while True:
    try:
        n1 = float(input("\nEnter first number = "))
        n2 = float(input("Enter second number = "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    
    print("1. Addition ")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice = ")

    if choice == "1":
        print("Result:", n1 + n2)

    elif choice == "2":
        print("Result:", n1 - n2)

    elif choice == "3":
        print("Result:", n1 * n2)

    elif choice == "4":
        if n2 == 0:
            print("Error: Cannot divide by zero.")
        else:
            print("Result:", n1 / n2)

    else:
        print("Invalid operation choice.")

    again = input("\nDo you want to calculate again? (yes/no): ")

    if again.lower() != "yes":
        print("Calculator operation completed")
        break
