import argparse

parser = argparse.ArgumentParser(description="Simple Calculator")

parser.add_argument("num1", type=float, help = "firstnumber")
parser.add_argument("num2", type=float, help = "secondnumber")
parser.add_argument("operation", choices=["add", "sub", "mul", "div"])

args = parser.parse_args()

if(args.operation == "add"):
    print(f"{args.num1 + args.num2}")
elif(args.operation == "sub"):
    print(f"{args.num1 - args.num2}")
elif(args.operation == "mul"):
    print(f"{args.num1 * args.num2}")
elif(args.operation == "div"):
    print(f"{args.num1 / args.num2}")
else:
    print("Invalid")
