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
