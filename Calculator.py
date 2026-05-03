first = float(input("Enter your first number : "));
operation = input("Enter your operation : ");
second = float(input("Enter your second number : "));

if operation == "+":
    result = first + second
    print("The result is : ",result)
elif operation == "-":
    result = first - second
    print("The result is : ",result)
elif operation == "*":
    result = first * second
    print("The result is : ",result)
elif operation == "/":
    if second != 0:
        result = first / second
        print("The result is : ",result)
