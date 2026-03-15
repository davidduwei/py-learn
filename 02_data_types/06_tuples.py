# 06_tuples.py

# 元组
fruits = ("apple", "banana", "cherry")
numbers = (1, 2, 3, 4, 5)

print(fruits, type(fruits))
print(numbers, type(numbers))

# 元组操作（元组不可修改）
print("fruits[0] =", fruits[0])  # 索引
print("fruits[1:3] =", fruits[1:3])  # 切片
print("len(fruits) =", len(fruits))  # 长度

# 尝试修改元组会报错
# fruits[0] = "orange"  # 这行代码会报错
