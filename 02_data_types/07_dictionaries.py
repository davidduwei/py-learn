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
