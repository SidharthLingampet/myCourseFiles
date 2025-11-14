# := is the walrus operator
while(data := input("Enter the value : ")):
    print(data)
    if(data == "q"):
        break
# walrus operator is much better way to do
# this type of things to value is being collected inside a not just only
# for add(20) > 10 and function can be called for once only and checking
# the return value is blanck or not
# if it is a entered value is blanck the break is executed for above while conditions
def add(x):
    return x
if(a := add(20) > 10):
    print(a)
else:
    print("not greater than a")

