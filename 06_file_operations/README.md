# Python文件操作

## 1. 文件的打开和关闭

### 代码示例

```python
# 01_file_open_close.py

# 打开文件（默认模式为'r'，只读）
file = open("example.txt", "r")

# 关闭文件
file.close()

# 使用with语句（推荐）
with open("example.txt", "r") as file:
    # 在这里操作文件
    pass
# 文件会自动关闭

# 打开模式
# 'r' - 只读（默认）
# 'w' - 写入（会覆盖已有内容）
# 'a' - 追加（在文件末尾添加内容）
# 'x' - 独占创建（如果文件已存在则失败）
# 'b' - 二进制模式
# 't' - 文本模式（默认）
# '+' - 读写模式

# 示例：写入模式
with open("example.txt", "w") as file:
    file.write("Hello, World!")

# 示例：追加模式
with open("example.txt", "a") as file:
    file.write("\nWelcome to Python!")
```

## 2. 文件的读取

### 代码示例

```python
# 02_file_read.py

# 读取整个文件
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

# 逐行读取
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip()去除换行符

# 读取指定字节数
with open("example.txt", "r") as file:
    content = file.read(10)  # 读取前10个字符
    print(content)

# 读取所有行到列表
with open("example.txt", "r") as file:
    lines = file.readlines()
    print(lines)

# 遍历列表
for line in lines:
    print(line.strip())
```

## 3. 文件的写入

### 代码示例

```python
# 03_file_write.py

# 写入字符串
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Welcome to Python!\n")

# 写入列表
lines = ["First line\n", "Second line\n", "Third line\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)

# 追加内容
with open("output.txt", "a") as file:
    file.write("Fourth line\n")

# 写入二进制数据
with open("binary.bin", "wb") as file:
    file.write(b"Hello, Binary!")
```

## 4. 文件的定位

### 代码示例

```python
# 04_file_seek.py

with open("example.txt", "r") as file:
    # 获取当前位置
    print("初始位置:", file.tell())
    
    # 读取一些内容
    content = file.read(5)
    print("读取的内容:", content)
    print("当前位置:", file.tell())
    
    # 移动到文件开头
    file.seek(0)
    print("移动到开头后位置:", file.tell())
    
    # 移动到指定位置
    file.seek(10)
    print("移动到位置10后:", file.tell())
    
    # 读取剩余内容
    content = file.read()
    print("剩余内容:", content)
```

## 5. 文件和目录操作

### 代码示例

```python
# 05_file_directory_operations.py

import os

# 获取当前目录
print("当前目录:", os.getcwd())

# 列出目录内容
print("目录内容:", os.listdir("."))

# 创建目录
os.makedirs("new_directory", exist_ok=True)
print("创建目录后:", os.listdir("."))

# 重命名文件或目录
if os.path.exists("example.txt"):
    os.rename("example.txt", "renamed_example.txt")
    print("重命名后:", os.listdir("."))

# 删除文件
if os.path.exists("binary.bin"):
    os.remove("binary.bin")
    print("删除文件后:", os.listdir("."))

# 删除目录
if os.path.exists("new_directory"):
    os.rmdir("new_directory")
    print("删除目录后:", os.listdir("."))

# 检查文件或目录是否存在
print("example.txt exists:", os.path.exists("example.txt"))
print("renamed_example.txt exists:", os.path.exists("renamed_example.txt"))

# 检查是否是文件
print("renamed_example.txt is file:", os.path.isfile("renamed_example.txt"))

# 检查是否是目录
print(". is directory:", os.path.isdir("."))

# 获取文件大小
if os.path.exists("renamed_example.txt"):
    print("文件大小:", os.path.getsize("renamed_example.txt"), "bytes")
```

## 6. CSV文件操作

### 代码示例

```python
# 06_csv_operations.py

import csv

# 写入CSV文件
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Alice", 25, "New York"])
    writer.writerow(["Bob", 30, "London"])
    writer.writerow(["Charlie", 35, "Paris"])

# 读取CSV文件
print("读取CSV文件:")
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# 使用DictWriter写入
with open("data_dict.csv", "w", newline="") as file:
    fieldnames = ["Name", "Age", "City"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"Name": "Alice", "Age": 25, "City": "New York"})
    writer.writerow({"Name": "Bob", "Age": 30, "City": "London"})

# 使用DictReader读取
print("\n使用DictReader读取:")
with open("data_dict.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)
        print(f"Name: {row['Name']}, Age: {row['Age']}, City: {row['City']}")
```

## 7. JSON文件操作

### 代码示例

```python
# 07_json_operations.py

import json

# 写入JSON文件
data = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "traveling", "coding"],
    "is_student": False
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=4)  # indent参数使输出更美观

# 读取JSON文件
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print("加载的JSON数据:")
    print(loaded_data)
    print(f"Name: {loaded_data['name']}")
    print(f"Hobbies: {loaded_data['hobbies']}")

# JSON字符串和Python对象转换
json_str = '{"name": "Bob", "age": 30, "city": "London"}'
python_obj = json.loads(json_str)
print("\n从JSON字符串转换:")
print(python_obj)

python_obj2 = {"name": "Charlie", "age": 35, "city": "Paris"}
json_str2 = json.dumps(python_obj2, indent=2)
print("\n转换为JSON字符串:")
print(json_str2)
```

## 8. 异常处理

### 代码示例

```python
# 08_file_exceptions.py

try:
    with open("non_existent_file.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("错误: 文件不存在")
except PermissionError:
    print("错误: 没有权限访问文件")
except Exception as e:
    print(f"错误: {e}")
finally:
    print("无论是否发生异常，都会执行这里")

# 处理多个文件
files = ["file1.txt", "file2.txt", "file3.txt"]

for file_name in files:
    try:
        with open(file_name, "r") as file:
            content = file.read()
            print(f"{file_name} 内容: {content}")
    except FileNotFoundError:
        print(f"{file_name} 不存在")
```

## 练习

1. 编写一个程序，读取一个文本文件的内容并统计其中的单词数量
2. 编写一个程序，将一个文本文件的内容复制到另一个文件中
3. 编写一个程序，读取CSV文件并计算其中某一列的平均值
4. 编写一个程序，将Python字典保存为JSON文件
5. 编写一个程序，创建一个目录结构，并在其中创建几个文件
