# Python函数

## 1. 函数的定义和调用

### 代码示例

```python
# 01_function_definition.py

# 定义函数
def greet():
    """打印问候语"""
    print("Hello, World!")

# 调用函数
greet()

# 带参数的函数
def greet_name(name):
    """向指定的人打招呼"""
    print(f"Hello, {name}!")

# 调用带参数的函数
greet_name("Alice")

# 带返回值的函数
def add(a, b):
    """计算两个数的和"""
    return a + b

# 调用带返回值的函数
result = add(3, 5)
print("3 + 5 =", result)
```

## 2. 函数参数

### 2.1 位置参数

### 代码示例

```python
# 02_positional_args.py

def describe_pet(animal_type, pet_name):
    """描述宠物"""
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

# 按照位置传递参数
describe_pet("hamster", "Harry")
describe_pet("dog", "Willie")
```

### 2.2 默认参数

### 代码示例

```python
# 03_default_args.py

def describe_pet(pet_name, animal_type="dog"):
    """描述宠物，默认动物类型是狗"""
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

# 使用默认参数
describe_pet("Willie")  # 默认为狗
describe_pet("Harry", "hamster")  # 显式指定为仓鼠
```

### 2.3 关键字参数

### 代码示例

```python
# 04_keyword_args.py

def describe_pet(animal_type, pet_name):
    """描述宠物"""
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

# 使用关键字参数
describe_pet(animal_type="hamster", pet_name="Harry")
describe_pet(pet_name="Willie", animal_type="dog")
```

### 2.4 可变参数

### 代码示例

```python
# 05_variable_args.py

# 可变位置参数（*args）
def make_pizza(*toppings):
    """打印顾客点的所有配料"""
    print("Making a pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

# 调用可变参数函数
make_pizza("pepperoni")
make_pizza("mushrooms", "green peppers", "extra cheese")

# 可变关键字参数（**kwargs）
def build_profile(first, last, **user_info):
    """创建一个包含用户信息的字典"""
    user_info["first_name"] = first
    user_info["last_name"] = last
    return user_info

# 调用可变关键字参数函数
user_profile = build_profile("albert", "einstein", location="princeton", field="physics")
print(user_profile)
```

## 3. 递归函数

### 代码示例

```python
# 06_recursive_functions.py

# 计算阶乘
def factorial(n):
    """计算阶乘"""
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)

# 调用递归函数
print("5! =", factorial(5))

# 斐波那契数列
def fibonacci(n):
    """计算斐波那契数列的第n项"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# 调用递归函数
print("斐波那契数列第10项:", fibonacci(10))
```

## 4. 匿名函数（lambda）

### 代码示例

```python
# 07_lambda_functions.py

# 基本lambda函数
double = lambda x: x * 2
print(double(5))

# 在列表排序中使用lambda
tuples = [(1, 'one'), (3, 'three'), (2, 'two')]
tuples.sort(key=lambda x: x[0])  # 按第一个元素排序
print(tuples)

# 在filter()函数中使用lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# 在map()函数中使用lambda
squared = list(map(lambda x: x**2, numbers))
print(squared)
```

## 5. 函数作用域

### 代码示例

```python
# 08_function_scope.py

# 全局变量
x = 10

def test_global():
    """访问全局变量"""
    print(f"全局变量x: {x}")

def test_local():
    """定义局部变量"""
    x = 20  # 局部变量，不会修改全局变量
    print(f"局部变量x: {x}")

def test_global_modify():
    """修改全局变量"""
    global x
    x = 30
    print(f"修改后的全局变量x: {x}")

# 调用函数
test_global()
test_local()
print(f"调用test_local后，全局变量x: {x}")
test_global_modify()
print(f"调用test_global_modify后，全局变量x: {x}")
```

## 6. 闭包

### 代码示例

```python
# 09_closures.py

def outer_function(x):
    """外部函数"""
    def inner_function(y):
        """内部函数"""
        return x + y
    return inner_function

# 创建闭包
add_five = outer_function(5)
add_ten = outer_function(10)

# 调用闭包
print(add_five(3))  # 5 + 3 = 8
print(add_ten(3))   # 10 + 3 = 13
```

## 7. 装饰器

### 代码示例

```python
# 10_decorators.py

# 定义装饰器
def timing_decorator(func):
    """计时装饰器"""
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.4f} 秒")
        return result
    return wrapper

# 使用装饰器
@timing_decorator
def slow_function(n):
    """一个耗时的函数"""
    total = 0
    for i in range(n):
        total += i
    return total

# 调用被装饰的函数
result = slow_function(1000000)
print("结果:", result)
```

## 练习

1. 编写一个函数，计算两个数的乘积
2. 编写一个函数，判断一个数是否是素数
3. 编写一个函数，接收可变数量的参数，返回它们的和
4. 编写一个递归函数，计算列表的和
5. 编写一个装饰器，记录函数的调用次数

