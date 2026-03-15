# 03_for_loop.py

# 遍历列表
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 遍历字符串
word = "Python"
for letter in word:
    print(letter)

# 使用range()函数
for i in range(5):
    print(i)

# range(start, end, step)
for i in range(1, 10, 2):
    print(i)

# 遍历字典
person = {"name": "Alice", "age": 25, "city": "New York"}
for key, value in person.items():
    print(f"{key}: {value}")
