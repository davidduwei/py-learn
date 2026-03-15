# 08_sets.py

# 集合
fruits = {"apple", "banana", "cherry"}
numbers = {1, 2, 3, 4, 5}

print(fruits, type(fruits))
print(numbers, type(numbers))

# 集合操作
print("'apple' in fruits =", 'apple' in fruits)  # 检查元素是否存在

# 集合方法
fruits.add("orange")  # 添加元素
print("添加后:", fruits)

fruits.remove("banana")  # 删除元素
print("删除后:", fruits)

# 集合运算
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print("set1 | set2 =", set1 | set2)  # 并集
print("set1 & set2 =", set1 & set2)  # 交集
print("set1 - set2 =", set1 - set2)  # 差集
print("set2 - set1 =", set2 -  set1) # 差集