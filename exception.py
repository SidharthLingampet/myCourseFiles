try:
    num = int(input("Enter a number: "))
    result = 10 / num
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("Invalid input! Please enter a number.")
# Alternative using a tuple:
# now else block of code is printed when there is no exception

try:
    a = 24/10
except Exception as e:
    print(e)
else:
    print("no exception")