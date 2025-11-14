
# finnaly in exceptional handling always executed 
# try:
#     c = a / b
#     print(c)
# except Exception as e:
#     print(e)
# finally:
#     print("This is always executed")

# a = int(input("Enter value of a : "))
# b = int(input("Enter value of b : "))

def divide(a, b):
    try:
        c = a / b
        print(c)
    except Exception as e:
        print(e)
    # normal print function is not executed and the line is finally
    # without it's keyword not be printed when they exut in function
    # so it is can be used in function to co something
    finally:
        print("This is always executed")

a = int(input("Enter value of a : "))
b = int(input("Enter value of b : "))
divide(a, b)