# 1. For loop (list ke elements par chalana)
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)  # Har fruit ko print karega

# 2. For loop with range (numbers par chalana)
for i in range(1, 6):
    print(i)  # 1 se 5 tak numbers print karega

# 3. While loop (jab tak condition true ho)
count = 1
while count <= 5:
    print("Count:", count)
    count += 1  # count ko 1 barha do

# 4. Nested loop (loop ke andar loop)
for i in range(1, 4):
    for j in range(1, 3):
        print(f"i={i}, j={j}")

# 5. Loop with break (loop ko beech mein rokna)
for num in range(1, 10):
    if num == 5:
        break  # loop yahan ruk jayega
    print(num)

# 6. Loop with continue (kuch value skip karna)
for num in range(1, 6):
    if num == 3:
        continue  # 3 ko skip karega
    print(num)

# 7. While loop with user input (jab tak user 'exit' na likhe)
while True:
    user_input = input("Kuch likhein (exit likhne par loop ruk jayega): ")
    if user_input == "exit":
        break
    print("Aap ne likha:", user_input)


"""
for loop: kisi list ya range par repeat karne ke liye
while loop: jab tak condition true ho, repeat hota hai
break: loop ko turant rok deta hai
continue: current iteration skip kar deta hai
Nested loop: loop ke andar loop
User input ke sath loop bhi bana sakte hain
"""