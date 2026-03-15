# 06_continue_statement.py

# 在for循环中使用continue
fruits = ["apple", "banana", "cherry", "orange"]
for fruit in fruits:
    if fruit == "cherry":
        continue
    print(fruit)

# 在while循环中使用continue
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print(count)
