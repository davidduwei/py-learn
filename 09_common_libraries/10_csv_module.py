# csv模块的使用

import csv

# 写入CSV文件
print("=== 写入CSV文件 ===")
data = [
    ['Name', 'Age', 'City'],
    ['Alice', 30, 'New York'],
    ['Bob', 25, 'London'],
    ['Charlie', 35, 'Paris'],
    ['David', 40, 'Tokyo']
]

# 写入CSV文件
with open('people.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(data)
print("CSV data written to people.csv")

# 读取CSV文件
print("\n=== 读取CSV文件 ===")
with open('people.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# 使用DictWriter写入CSV
print("\n=== 使用DictWriter写入CSV ===")
fieldnames = ['name', 'age', 'city']
people = [
    {'name': 'Eve', 'age': 28, 'city': 'Berlin'},
    {'name': 'Frank', 'age': 32, 'city': 'Sydney'},
    {'name': 'Grace', 'age': 27, 'city': 'Toronto'}
]

with open('people_dict.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()  # 写入表头
    writer.writerows(people)
print("CSV data written to people_dict.csv using DictWriter")

# 使用DictReader读取CSV
print("\n=== 使用DictReader读取CSV ===")
with open('people_dict.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"Name: {row['name']}, Age: {row['age']}, City: {row['city']}")

# 处理不同的分隔符
print("\n=== 处理不同的分隔符 ===")
# 写入使用分号分隔的CSV
with open('people_semicolon.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['Name', 'Age', 'City'])
    writer.writerow(['Alice', 30, 'New York'])
    writer.writerow(['Bob', 25, 'London'])
print("Semicolon-separated CSV written to people_semicolon.csv")

# 读取使用分号分隔的CSV
with open('people_semicolon.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter=';')
    for row in reader:
        print(row)

# 处理带引号的字段
print("\n=== 处理带引号的字段 ===")
data_with_quotes = [
    ['Name', 'Description'],
    ['Alice', 'She said, "Hello!"'],
    ['Bob', 'He likes "Python" and "Java"']
]

with open('quotes.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, quoting=csv.QUOTE_ALL)  # 所有字段都加引号
    writer.writerows(data_with_quotes)
print("CSV with quotes written to quotes.csv")

# 读取带引号的CSV
with open('quotes.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# 追加数据到CSV
print("\n=== 追加数据到CSV ===")
new_people = [
    ['Henry', 38, 'Moscow'],
    ['Ivy', 29, 'Beijing']
]

with open('people.csv', 'a', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(new_people)
print("New data appended to people.csv")

# 验证追加结果
with open('people.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
