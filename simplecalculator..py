ch = "Yes"
while ch.lower() == "yes":  # lowercase comparison for flexibility
    try:
        a = int(input("Enter the first number: "))
        b = int(input("Enter the second number: "))
        print("Enter the choice:\n1. add\n2. sub\n3. mul\n4. div")
        o = int(input("Enter choice: "))

        match o:
            case 1:
                print(f"The result is {a + b}")
            case 2:
                print(f"The result is {a - b}")
            case 3:
                print(f"The result is {a * b}")
            case 4:
                print(f"The result is {a / b}")
            case _:  # use underscore (_) instead of 'default'
                print("Invalid choice")

        # move this outside the match block (so it always executes)
        ch = input("Do you want to continue? (Yes/No): ")

    except Exception as e:
        print(e, "— it is an exception")
