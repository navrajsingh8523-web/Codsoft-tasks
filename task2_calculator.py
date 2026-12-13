print("= = = = = = SIMPLE CALCULATOR = = = = = =")

while True:
    a = float(input("Enter the first number:"))
    b = float(input("Enter the second number:"))

    print("1. +")
    print("2. -")
    print("3. *")
    print("4. /")
    
    operator = input("Choose you operator between (1-4):")
    
    if (operator=='+'):
        print("Result:", a+b)

    elif (operator == '-'):
        print("Result:", a-b)

    elif (operator == '*'):
        print("Result:", a*b)

    elif (operator == '/'):
        if b!=0:
            print("Result:", a/b)
        else:
            print("Cannot divide by 0")

    else:
        print("invalid operator")

    choice = input("Do you want to make another calculations or not (yes/no)?")

    if choice.lower() !='yes':
        print("Thanks for using the calculator 🌞")
        break