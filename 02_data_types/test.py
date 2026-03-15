#编写一个程序，创建一个包含5个元素的列表，然后打印列表的长度和第三个元素
mylist = [1,2,3,4,5]
print(len(mylist))
print(mylist[2])

#编写一个程序，创建一个字典，包含姓名、年龄和城市，然后修改年龄并添加一个新的键值对

dict = {'name': '张三', 'age': 18, 'city': '北京'}
print(dict)
dict['age'] = 20
print(dict)
dict['gender'] = '男'
print(dict)

#编写一个程序，创建两个集合，计算它们的并集、交集和差集
set1 = {1,2,3,4,5}
set2 = {3,4,5,6,7}
print(set1 | set2)
print(set1 & set2)
print(set1 - set2)
print(set2 - set1)

#编写一个程序，将字符串"123"转换为整数，将整数123转换为字符串
num = int("123")
print(num, type(num))
str_num = str(123)
print(str_num, type(str_num))