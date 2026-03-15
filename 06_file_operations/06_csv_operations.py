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
