# Python控制流程

## 1. 条件语句

### 1.1 if语句

### 代码示例

```python
# 01_if_statement.py

# 基本if语句
age = 18
if age >= 18:
    print("你已经成年了")

# if-else语句
age = 16
if age >= 18:
    print("你已经成年了")
else:
    print("你还未成年")

# if-elif-else语句
score = 85
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```

### 1.2 嵌套if语句

### 代码示例

```python
# 02_nested_if.py

num = 15
if num > 10:
    print("数字大于10")
    if num % 2 == 0:
        print("数字是偶数")
    else:
        print("数字是奇数")
else:
    print("数字小于或等于10")
```

## 2. 循环语句

### 2.1 for循环

### 代码示例

```python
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
```

### 2.2 while循环

### 代码示例

```python
# 04_while_loop.py

# 基本while循环
count = 0
while count < 5:
    print(count)
    count += 1

# while循环与else
count = 0
while count < 5:
    print(count)
    count += 1
else:
    print("循环结束")

# 无限循环（谨慎使用）
# while True:
#     print("这是一个无限循环")
```

## 3. 循环控制语句

### 3.1 break语句

### 代码示例

```python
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
```

### 3.2 continue语句

### 代码示例

```python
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
```

### 3.3 pass语句

### 代码示例

```python
# 07_pass_statement.py

# 在if语句中使用pass
age = 18
if age >= 18:
    pass  # 暂时不做任何处理
else:
    print("你还未成年")

# 在for循环中使用pass
for i in range(5):
    pass  # 暂时不做任何处理

# 在函数中使用pass
def my_function():
    pass  # 暂时不做任何处理
```

## 4. 条件表达式（三元运算符）

### 代码示例

```python
# 08_ternary_operator.py

# 基本语法：value_if_true if condition else value_if_false
age = 18
status = "成年" if age >= 18 else "未成年"
print(status)

# 嵌套条件表达式
a = 10
b = 20
result = "a > b" if a > b else ("a < b" if a < b else "a == b")
print(result)
```

## 5. 列表推导式

### 代码示例

```python
# 09_list_comprehension.py

# 基本列表推导式
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print(squared)

# 带条件的列表推导式
even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)

# 嵌套列表推导式
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)
```

## 练习

1. 编写一个程序，根据用户输入的成绩，输出对应的等级（优秀、良好、及格、不及格）
2. 编写一个程序，使用for循环打印1到100之间的所有偶数
3. 编写一个程序，使用while循环计算1到100的和
4. 编写一个程序，使用列表推导式生成1到20之间的所有奇数的平方
5. 编写一个程序，使用嵌套if语句判断一个数是否是正数、负数还是零，并且是否是偶数
