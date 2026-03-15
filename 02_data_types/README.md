# Python数据类型

## 1. 基本数据类型

### 1.1 整数 (int)

### 代码示例

```python
# 01_integers.py

# 整数
x = 10
y = -5
z = 0

print(x, type(x))
print(y, type(y))
print(z, type(z))

# 整数运算
print("10 + 5 =", 10 + 5)
print("10 - 5 =", 10 - 5)
print("10 * 5 =", 10 * 5)
print("10 / 5 =", 10 / 5)  # 浮点数结果
print("10 // 5 =", 10 // 5)  # 整数除法
print("10 % 5 =", 10 % 5)  # 取余数
print("10 ** 2 =", 10 ** 2)  # 幂运算
```

### 1.2 浮点数 (float)

### 代码示例

```python
# 02_floats.py

# 浮点数
x = 3.14
y = -2.5
z = 0.0

print(x, type(x))
print(y, type(y))
print(z, type(z))

# 浮点数运算
print("3.14 + 2.5 =", 3.14 + 2.5)
print("3.14 - 2.5 =", 3.14 - 2.5)
print("3.14 * 2.5 =", 3.14 * 2.5)
print("3.14 / 2.5 =", 3.14 / 2.5)
```

### 1.3 布尔值 (bool)

### 代码示例

```python
# 03_booleans.py

# 布尔值
t = True
f = False

print(t, type(t))
print(f, type(f))

# 布尔运算
print("True and False =", True and False)
print("True or False =", True or False)
print("not True =", not True)

# 比较运算
print("10 > 5 =", 10 > 5)
print("10 == 5 =", 10 == 5)
print("10 != 5 =", 10 != 5)
```

### 1.4 字符串 (str)

### 代码示例

```python
# 04_strings.py

# 字符串
s1 = "Hello"
s2 = 'World'
s3 = """多行
字符串"""

print(s1, type(s1))
print(s2, type(s2))
print(s3, type(s3))

# 字符串操作
print("s1 + s2 =", s1 + s2)  # 拼接
print("s1 * 3 =", s1 * 3)  # 重复
print("s1[0] =", s1[0])  # 索引
print("s1[1:3] =", s1[1:3])  # 切片
print("len(s1) =", len(s1))  # 长度

# 字符串方法
print("s1.upper() =", s1.upper())
print("s1.lower() =", s1.lower())
print("s1.strip() =", s1.strip())
print("s1.split('e') =", s1.split('e'))
print("'e' in s1 =", 'e' in s1)
```

## 2. 复合数据类型

### 2.1 列表 (list)

### 代码示例

```python
# 05_lists.py

# 列表
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = ["apple", 1, 3.14, True]

print(fruits, type(fruits))
print(numbers, type(numbers))
print(mixed, type(mixed))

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
```

### 2.2 元组 (tuple)

### 代码示例

```python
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
```

### 2.3 字典 (dict)

### 代码示例

```python
# 07_dictionaries.py

# 字典
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

print(person, type(person))

# 字典操作
print("person['name'] =", person['name'])  # 访问值
print("'age' in person =", 'age' in person)  # 检查键是否存在

# 修改字典
person['age'] = 26  # 修改值
print("修改后:", person)

person['country'] = "USA"  # 添加键值对
print("添加后:", person)

# 字典方法
print("person.keys() =", list(person.keys()))  # 获取所有键
print("person.values() =", list(person.values()))  # 获取所有值
print("person.items() =", list(person.items()))  # 获取所有键值对

# 删除键值对
del person['city']
print("删除后:", person)
```

### 2.4 集合 (set)

### 代码示例

```python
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
```

## 3. 类型转换

### 代码示例

```python
# 09_type_conversion.py

# 整数转字符串
x = 10
s = str(x)
print(s, type(s))

# 字符串转整数
s = "100"
x = int(s)
print(x, type(x))

# 浮点数转整数
f = 3.14
x = int(f)
print(x, type(x))

# 整数转浮点数
x = 10
f = float(x)
print(f, type(f))

# 字符串转浮点数
s = "3.14"
f = float(s)
print(f, type(f))

# 布尔值转整数
t = True
x = int(t)
print(x, type(x))

f = False
x = int(f)
print(x, type(x))
```

## 练习

1. 编写一个程序，创建一个包含5个元素的列表，然后打印列表的长度和第三个元素
2. 编写一个程序，创建一个字典，包含姓名、年龄和城市，然后修改年龄并添加一个新的键值对
3. 编写一个程序，将字符串"123"转换为整数，将整数123转换为字符串
4. 编写一个程序，创建两个集合，计算它们的并集、交集和差集
