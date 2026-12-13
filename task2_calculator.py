while True:

    num1 = float(input("Enter first number: "))

    while True:
        operator = input("Enter operator (+, -, *, /): ")

        if operator in ["+", "-", "*", "/"]:
            break
        else:
            print("Please choose the above given operator only!")

    num2 = float(input("Enter second number: "))

    if operator == "+":
        print("Result:", num1 + num2)

    elif operator == "-":
        print("Result:", num1 - num2)

    elif operator == "*":
        print("Result:", num1 * num2)

    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero!")

    choice = input("\nDo you want to make another calculation? (yes/no): ")

    if choice.lower() != "yes":
        print("Thank you for using the calculator!")
        break