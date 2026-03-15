# 05_lists.py

# 列表
from typing import Any


fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = ["apple", 1, 3.14, True]

print(fruits, type(fruits), type(fruits[0]))
print(numbers, type(numbers))
print(mixed, type[Any](mixed))

# 列表操作
print("fruits[0] =", fruits[0])  # 索引
print("fruits[1:3] =", fruits[1:3])  # 切片
print("len(fruits) =", len(fruits))  # 长度

# 列表方法
fruits.append("orange")  # 添加元素
print("添加后:", fruits)

fruits.remove("banana")  # 删除元素
print("删除后:", fruits)

fruits.sort()  # 排序
print("排序后:", fruits)

fruits.reverse()  # 反转
print("反转后:", fruits)
