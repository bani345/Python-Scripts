"""
List, Array, Tuple, Dictionary, Set - in sab ka use data ko organize karne ke liye hota hai. String, String slicing, 
Length, Type conversion, Comments, f-string, None, Type check karna - 
yeh sab basic programming concepts hain jo har programmer ko aane chahiye.

1. List
List ek aisi cheez hai jismein aap kai values (items) store kar sakte hain.
List ki values change ho sakti hain (mutable).
List square brackets [ ] mein likhi jati hai.
"""
fruits = ["apple", "banana", "mango"]
print(fruits[0])  # Output: apple
fruits.append("orange")  # List mein naya item add karna
print(fruits)

"""
2. Array
Python mein built-in array nahi hota, lekin list ko hi aam tor par array ki tarah use karte hain.
Agar aapko sirf numbers ka array chahiye to array module use kar sakte hain:
"""
import array
numbers = array.array('i', [1, 2, 3, 4])
print(numbers[1])  # Output: 2
#Lekin aam tor par Python mein list hi use hoti hai.

"""
3. Tuple
Tuple bhi list ki tarah hota hai, lekin iski values change nahi ho sakti (immutable).
Tuple round brackets ( ) mein likha jata hai.
"""
colors = ("red", "green", "blue")
print(colors[1])  # Output: green

"""
4. Dictionary
Dictionary key-value pairs store karti hai.
Curly brackets { } mein likhi jati hai.
"""
student = {"name": "Ali", "age": 20}
print(student["name"])  # Output: Ali

"""
5. Set
Set unique values store karta hai (duplicate nahi hoti).
Curly brackets { } mein likha jata hai.
Set unordered hota hai (iska koi specific order nahi hota).
"""
numbers = {1, 2, 3, 2}
print(numbers)  # Output: {1, 2, 3}



"""
List: kai cheezen ek sath, order mein, change ho sakti hain
Tuple: list ki tarah, lekin change nahi hoti
Dictionary: key-value ki form mein data
Set: sirf unique values
Array: numbers ka special list (rarely use hota hai, mostly list hi use hoti hai)
"""



# 1. String (text store karne ke liye)
name = "Ali"
message = "Hello, " + name + "!"
print(message)  # Output: Hello, Ali!

# 2. String slicing (hissa nikalna)
text = "Python"
print(text[0:2])   # Output: Py (0 se 1 index tak)
print(text[-1])    # Output: n (last character)

# 3. String length
print(len(text))   # Output: 6

# 4. String methods
print(text.upper())    # Output: PYTHON (saray letters capital)
print(text.lower())    # Output: python (saray letters small)
print(text.replace("Py", "My"))  # Output: Mython

# 5. Type conversion
num_str = "123"
num_int = int(num_str)  # string ko integer mein convert karna
print(num_int + 10)     # Output: 133

# 6. Comments (code ko explain karne ke liye)
# Yeh ek single-line comment hai

"""
Yeh ek
multi-line
comment hai
"""

# 7. Input lene ke baad use string hi milta hai
user_input = input("Kuch likhein: ")
print("Aap ne likha:", user_input)

# 8. f-string (string formatting)
age = 22
print(f"{name} ki age {age} hai")  # Output: Ali ki age 22 hai

# 9. List, tuple, dictionary, set (data structures)
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)
my_dict = {"name": "Ali", "age": 22}
my_set = {1, 2, 3}

# 10. None (khaali value)
empty = None
print(empty)  # Output: None

# 11. Type check karna
print(type(name))      # Output: <class 'str'>
print(type(my_list))   # Output: <class 'list'>


"""
String: text store karne ke liye
Slicing: string ka hissa nikalna
Length: len() se length maloom karna
Type conversion: string ko int ya float mein badalna
Comments: code ko explain karne ke liye
f-string: string ke andar variable use karna
None: khaali value
type(): variable ka type check karna
"""