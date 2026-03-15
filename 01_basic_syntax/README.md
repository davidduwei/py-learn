# Python基础语法

## 1. 第一个Python程序

### 代码示例

```python
# 01_hello_world.py
print("Hello, World!")
```

### 运行方法

```bash
python 01_hello_world.py
```

### 输出结果

```
Hello, World!
```

## 2. 注释

### 代码示例

```python
# 02_comments.py

# 这是单行注释

"""
这是多行注释
可以写很多行
"""

print("Hello, World!")  # 行尾注释
```

## 3. 缩进

### 代码示例

```python
# 03_indentation.py

if True:
    print("条件为真")  # 缩进4个空格
    print("这也是条件为真的代码")
print("这行代码不在if语句内")
```

## 4. 变量

### 代码示例

```python
# 04_variables.py

# 变量赋值
name = "Alice"
age = 25
height = 1.65
is_student = True

# 打印变量
print(name)
print(age)
print(height)
print(is_student)

# 修改变量值
age = 26
print("修改后的年龄:", age)
```

## 5. 命名规则

- 变量名只能包含字母、数字和下划线
- 变量名不能以数字开头
- 变量名区分大小写
- 避免使用Python关键字作为变量名

### 代码示例

```python
# 05_naming.py

# 正确的变量名
my_variable = 10
user_name = "Bob"
age123 = 30

# 错误的变量名
# 123age = 30  # 不能以数字开头
# my-variable = 10  # 不能使用连字符
# class = "Python"  # 不能使用关键字

print(my_variable)
print(user_name)
print(age123)
```

## 6. 多行语句

### 代码示例

```python
# 06_multiline.py

# 使用反斜杠
total = 1 + 2 + \
        3 + 4 + \
        5

# 使用括号
total2 = (1 + 2 +
          3 + 4 +
          5)

print(total)
print(total2)
```

## 7. 输入和输出

### 代码示例

```python
# 07_input_output.py

# 输入
name = input("请输入你的名字: ")
age = input("请输入你的年龄: ")

# 输出
print("你好,", name)
print("你今年", age, "岁")

# 格式化输出
print(f"你好, {name}! 你今年 {age} 岁")
print("你好, %s! 你今年 %s 岁" % (name, age))
print("你好, {}! 你今年 {} 岁".format(name, age))
```

## 练习

1. 编写一个程序，输出你的名字和年龄
2. 编写一个程序，计算两个数的和并输出
3. 编写一个程序，从用户输入获取两个数，计算它们的乘积并输出
