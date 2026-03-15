# json模块的使用

import json

# 字典转JSON字符串
print("=== 字典转JSON字符串 ===")
data = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "is_student": False,
    "courses": ["Math", "Science", "English"]
}

# 转换为JSON字符串
json_string = json.dumps(data)
print(f"JSON string: {json_string}")

# 美化输出
pretty_json = json.dumps(data, indent=2)
print(f"\nPretty JSON:\n{pretty_json}")

# JSON字符串转字典
print("\n=== JSON字符串转字典 ===")
json_str = '{"name": "Bob", "age": 25, "city": "London"}'
parsed_data = json.loads(json_str)
print(f"Parsed data: {parsed_data}")
print(f"Name: {parsed_data['name']}")
print(f"Age: {parsed_data['age']}")

# 写入JSON文件
print("\n=== 写入JSON文件 ===")
with open('data.json', 'w') as f:
    json.dump(data, f, indent=2)
print("JSON data written to data.json")

# 读取JSON文件
print("\n=== 读取JSON文件 ===")
with open('data.json', 'r') as f:
    loaded_data = json.load(f)
print(f"Loaded data: {loaded_data}")
print(f"Courses: {loaded_data['courses']}")

# 处理复杂数据
print("\n=== 处理复杂数据 ===")
complex_data = {
    "person": {
        "name": "Charlie",
        "details": {
            "age": 35,
            "address": {
                "street": "123 Main St",
                "city": "Boston"
            }
        }
    },
    "scores": [95, 87, 91, 89]
}

json_complex = json.dumps(complex_data, indent=2)
print(f"Complex JSON:\n{json_complex}")

# 自定义对象序列化
print("\n=== 自定义对象序列化 ===")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# 自定义编码器
def person_encoder(obj):
    if isinstance(obj, Person):
        return {"name": obj.name, "age": obj.age, "__person__": True}
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

# 创建Person对象
person = Person("David", 40)

# 序列化
person_json = json.dumps(person, default=person_encoder, indent=2)
print(f"Person JSON:\n{person_json}")

# 自定义解码器
def person_decoder(obj):
    if "__person__" in obj:
        return Person(obj["name"], obj["age"])
    return obj

# 反序列化
parsed_person = json.loads(person_json, object_hook=person_decoder)
print(f"\nParsed Person object: {parsed_person}")
print(f"Person name: {parsed_person.name}")
print(f"Person age: {parsed_person.age}")
