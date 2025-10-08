# Advanced Calculator in Python
# Yeh calculator user se operation aur numbers leta hai aur result show karta hai.
# Is mein addition, subtraction, multiplication, division, power, aur modulus shamil hain.

def add(x, y):
    # Do numbers ko add karta hai
    return x + y

def subtract(x, y):
    # Do numbers ko subtract karta hai
    return x - y

def multiply(x, y):
    # Do numbers ko multiply karta hai
    return x * y

def divide(x, y):
    # Do numbers ko divide karta hai, zero division check karta hai
    if y == 0:
        return "Error: Division by zero!"
    return x / y

def power(x, y):
    # Pehle number ko doosre number ki power par uthata hai
    return x ** y

def modulus(x, y):
    # Pehle number ko doosre number se divide kar ke remainder deta hai
    return x % y

def main():
    print("Advanced Calculator")
    print("Operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Modulus (%)")

    # User se operation ka input lena
    choice = input("Select operation (1/2/3/4/5/6): ")

    # User se numbers ka input lena
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    # Operation ke hisaab se function call karna
    if choice == '1' or choice == '+':
        result = add(num1, num2)
        print(f"Result: {num1} + {num2} = {result}")
    elif choice == '2' or choice == '-':
        result = subtract(num1, num2)
        print(f"Result: {num1} - {num2} = {result}")
    elif choice == '3' or choice == '*':
        result = multiply(num1, num2)
        print(f"Result: {num1} * {num2} = {result}")
    elif choice == '4' or choice == '/':
        result = divide(num1, num2)
        print(f"Result: {num1} / {num2} = {result}")
    elif choice == '5' or choice == '**':
        result = power(num1, num2)
        print(f"Result: {num1} ** {num2} = {result}")
    elif choice == '6' or choice == '%':
        result = modulus(num1, num2)
        print(f"Result: {num1} % {num2} = {result}")
    else:
        print("Invalid operation selected!")

# Program ka entry point
if __name__ == "__main__":
    main()  