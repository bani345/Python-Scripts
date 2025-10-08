# User se teen cheezen input lena
num1 = int(input("Pehla number likhein: "))
num2 = int(input("Dosra number likhein: "))
marks = int(input("Apne marks likhein: "))

# 1. Simple if condition
if num1 > 0:
    print("num1 positive hai")

# 2. if-else condition
if num1 > num2:
    print("num1 num2 se bara hai")
else:
    print("num1 num2 se chota ya barabar hai")

# 3. if-elif-else (multiple conditions)
if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")

# 4. Nested if (if ke andar if)
if num1 > 10:
    print("num1 10 se bara hai")
    if num1 > 20:
        print("num1 20 se bhi bara hai")

# 5. Logical operators (and, or, not)
if num1 > 0 and num2 > 0:
    print("Dono numbers positive hain")

if num1 > 0 or num2 > 0:
    print("Kam az kam aik number positive hai")

if not num1 < 0:
    print("num1 negative nahi hai")

# 6. Comparison operators
if num1 == num2:
    print("Dono numbers barabar hain")
if num1 != num2:
    print("Numbers barabar nahi hain")
if num1 < num2:
    print("num1 num2 se chota hai")
if num1 >= num2:
    print("num1 num2 se bara ya barabar hai")

# 7. Ternary operator (short if-else)
is_even = "Even" if num1 % 2 == 0 else "Odd"
print(f"num1 {is_even} hai")

# 8. Multiple conditions ek line mein (chaining)
if 5 < num1 < 15:
    print("num1 5 aur 15 ke darmiyan hai")