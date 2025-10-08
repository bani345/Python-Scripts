"""
1.Variable
Variable wo hota hai jismein aap koi bhi value store kar sakte hain.
"""
name = "Ali"         # yahan 'name' aik variable hai, jismein "Ali" store hai
age = 20             # 'age' aik variable hai, jismein 20 store hai

"""
2. Constant
Python mein constant ka concept convention par hai (rule nahi). Constant ka naam ALL CAPS mein likhte hain.
"""
PI = 3.14            # 'PI' aik constant hai, isay change nahi karna chahiye
MAX_USERS = 100      # 'MAX_USERS' bhi aik constant hai

"""
3. Input lena (user se)
User se koi value lene ke liye input() function use hota hai.
"""
user_name = input("Apna naam likhein: ")
print("Aapka naam hai:", user_name)

"""
4. Print karna (output dikhana)
Screen par koi bhi cheez dikhane ke liye print() use hota hai.
"""
print("Hello, World!")  # Simple message print karna

"""
5. Simple Function
Function ek block hota hai jo koi kaam karta hai.
"""
def greet(name):
    print("Hello,", name)

greet("Ali")   # Output: Hello, Ali

"""
6. List (Multiple values store karna)
List ek tarah ka variable hai jismein kai values store ho sakti hain.
"""
fruits = ["apple", "banana", "mango"]
print(fruits[0])   # Output: apple