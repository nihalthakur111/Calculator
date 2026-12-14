def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    print("Simple Calculator")
    print("Operations: +  -  *  /")
    print("Type 'q' to quit\n")

    while True:
        op = input("Enter operation (+, -, *, /) or 'q': ").strip()
        if op.lower() == 'q':
            print("Goodbye!")
            break
        if op not in ('+', '-', '*', '/'):
            print("Invalid operation, try again.\n")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers.\n")
            continue

        if op == '+':
            result = add(a, b)
        elif op == '-':
            result = subtract(a, b)
        elif op == '*':
            result = multiply(a, b)
        else:
            result = divide(a, b)

        print(f"Result: {result}\n")

calculator()