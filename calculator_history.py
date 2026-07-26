while True:

    print("\n==== Calculator ====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose:")

    if choice == "5":

        break
    num1 = float(input("First Number:"))

    num2 = float(input("Second Number:"))

    if choice == "1":

        result = num1 + num2

        operation = "+"
    
    elif choice == "2":

        result = num1 - num2

        operation = "-"

    elif choice == "3":

        result = num1 * num2

        operation = "*"

    elif choice == "4":
        if num2 == 0:

            print("Cannot divide by zero.")

            continue

        result = num1 / num2

        operation = "/"

    else:

        print("Invalid choice.")

        continue

    print("Result:", result)

    file = open("history.txt","a")

    file.write(f"{num1} {operation} {num2} = {result}\n")

    file.close()

