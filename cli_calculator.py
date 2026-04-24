def calculate(num1, num2, operator):
    try:
        if operator == '+':
            return num1 + num2
        elif operator == '-':
            return num1 - num2
        elif operator == '*':
            return num1 * num2
        elif operator == '/':
            if num2 == 0:
                return "Error: Division by zero!"
            return num1 / num2
        else:
            return "Invalid operator!"
    except Exception as e:
        return f"Error: {e}"


print("🧮 Simple CLI Calculator")
print("Operations: +  -  *  /")

while True:
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+ - * /): ")
        num2 = float(input("Enter second number: "))

        result = calculate(num1, num2, operator)
        print("Result:", result)

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    choice = input("Do you want to continue? (y/n): ").lower()
    if choice != 'y':
        print("Goodbye!")
        break