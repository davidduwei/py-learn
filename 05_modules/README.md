# Python模块和包

## 1. 模块的导入和使用

### 代码示例

```python
# 01_module_import.py

# 导入整个模块
import math

# 使用模块中的函数
print("π的值:", math.pi)
print("平方根:", math.sqrt(16))
print("正弦值:", math.sin(math.pi/2))

# 导入模块中的特定函数
from math import pi, sqrt

print("π的值:", pi)
print("平方根:", sqrt(25))

# 导入模块中的所有函数
from math import *

print("余弦值:", cos(0))
print("正切值:", tan(math.pi/4))

# 使用别名
import math as m

print("π的值:", m.pi)
print("平方根:", m.sqrt(36))
```

## 2. 创建自定义模块

### 代码示例

**创建一个名为 `my_module.py` 的文件:**

```python
# my_module.py

# 模块级变量
PI = 3.14159

# 函数
def greet(name):
    """向指定的人打招呼"""
    return f"Hello, {name}!"

def calculate_area(radius):
    """计算圆的面积"""
    return PI * radius ** 2

def calculate_circumference(radius):
    """计算圆的周长"""
    return 2 * PI * radius
```

**使用自定义模块:**

```python
# 02_custom_module.py

# 导入自定义模块
import my_module

# 使用模块中的变量
print("PI的值:", my_module.PI)

# 使用模块中的函数
print(my_module.greet("Alice"))
print("圆的面积:", my_module.calculate_area(5))
print("圆的周长:", my_module.calculate_circumference(5))

# 导入模块中的特定函数
from my_module import greet, calculate_area

print(greet("Bob"))
print("圆的面积:", calculate_area(10))
```

## 3. 包的创建和使用

### 代码示例

**创建包结构:**

```
my_package/
├── __init__.py
├── module1.py
└── module2.py
```

**`__init__.py` 文件:**

```python
# my_package/__init__.py

# 包级变量
PACKAGE_NAME = "my_package"

# 导入子模块中的函数
from .module1 import greet
from .module2 import calculate
```

**`module1.py` 文件:**

```python
# my_package/module1.py

def greet(name):
    """向指定的人打招呼"""
    return f"Hello, {name} from module1!"
```

**`module2.py` 文件:**

```python
# my_package/module2.py

def calculate(a, b, operation="add"):
    """执行基本计算"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            return "除数不能为零"
    else:
        return "不支持的操作"
```

**使用包:**

```python
# 03_package_usage.py

# 导入整个包
import my_package

# 使用包级变量
print("包名:", my_package.PACKAGE_NAME)

# 使用包中的函数
print(my_package.greet("Alice"))
print(my_package.calculate(10, 5, "add"))
print(my_package.calculate(10, 5, "multiply"))

# 导入包中的特定模块
from my_package import module1, module2

print(module1.greet("Bob"))
print(module2.calculate(10, 5, "subtract"))

# 直接导入包中的函数
from my_package import greet, calculate

print(greet("Charlie"))
print(calculate(10, 5, "divide"))
```

## 4. 相对导入

### 代码示例

**在包内部使用相对导入:**

```python
# my_package/module3.py

# 相对导入同一包中的模块
from . import module1
from .module2 import calculate

print(module1.greet("David"))
print(calculate(20, 5, "add"))

# 相对导入父包
# from .. import some_module  # 从父包导入
```

## 5. 模块搜索路径

### 代码示例

```python
# 04_module_search_path.py

import sys

# 查看模块搜索路径
print("模块搜索路径:")
for path in sys.path:
    print(path)

# 添加自定义搜索路径
sys.path.append("/path/to/your/modules")
print("\n添加后的搜索路径:")
print(sys.path[-1])
```

## 6. 内置模块

### 代码示例

```python
# 05_builtin_modules.py

# os模块 - 操作系统相关功能
import os

print("当前目录:", os.getcwd())
print("环境变量:", os.environ.get("PATH"))

# sys模块 - Python解释器相关功能
import sys

print("Python版本:", sys.version)
print("命令行参数:", sys.argv)

# datetime模块 - 日期和时间
from datetime import datetime, date, time

now = datetime.now()
print("当前时间:", now)
print("当前日期:", date.today())

# random模块 - 随机数生成
import random

print("随机整数:", random.randint(1, 100))
print("随机浮点数:", random.random())

# json模块 - JSON处理
import json

data = {"name": "Alice", "age": 25, "city": "New York"}
json_str = json.dumps(data)
print("JSON字符串:", json_str)

parsed_data = json.loads(json_str)
print("解析后的数据:", parsed_data)

# csv模块 - CSV文件处理
import csv

# 写入CSV文件
with open("example.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "city"])
    writer.writerow(["Alice", 25, "New York"])
    writer.writerow(["Bob", 30, "London"])

# 读取CSV文件
print("\n读取CSV文件:")
with open("example.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```

## 练习

1. 创建一个名为 `calculator.py` 的模块，包含加减乘除四个函数
2. 创建一个名为 `shapes` 的包，包含计算不同形状面积的模块
3. 导入并使用你创建的模块和包
4. 探索至少3个内置模块的功能
5. 编写一个程序，使用 `os` 模块创建一个新目录，使用 `datetime` 模块记录当前时间
