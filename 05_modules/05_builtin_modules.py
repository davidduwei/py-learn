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
