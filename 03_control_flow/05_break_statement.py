# 05_break_statement.py

# 在for循环中使用break
fruits = ["apple", "banana", "cherry", "orange"]
for fruit in fruits:
    if fruit == "cherry":
        break
    print(fruit)

# 在while循环中使用break
count = 0
while count < 10:
    print(count)
    if count == 5:
        break
    count += 1
