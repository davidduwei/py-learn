# collections模块的使用

from collections import Counter, defaultdict, OrderedDict, deque, namedtuple

# Counter - 计数工具
print("=== Counter ===")
text = "hello world hello"
count = Counter(text)
print(f"Character counts: {count}")
print(f"Most common characters: {count.most_common(3)}")

# 计算列表中元素的频率
numbers = [1, 2, 3, 2, 1, 3, 3, 4, 5, 4, 4, 4]
num_count = Counter(numbers)
print(f"Number counts: {num_count}")

# defaultdict - 带默认值的字典
print("\n=== defaultdict ===")
d = defaultdict(int)  # 默认值为0
d['a'] += 1
d['b'] += 2
print(f"defaultdict with int default: {dict(d)}")

# 使用list作为默认值
d2 = defaultdict(list)
d2['fruits'].append('apple')
d2['fruits'].append('banana')
d2['vegetables'].append('carrot')
print(f"defaultdict with list default: {dict(d2)}")

# OrderedDict - 保持插入顺序的字典
print("\n=== OrderedDict ===")
od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3
print(f"OrderedDict: {dict(od)}")

# 注意：在Python 3.7+中，普通字典也保持插入顺序
regular_dict = {}
regular_dict['a'] = 1
regular_dict['b'] = 2
regular_dict['c'] = 3
print(f"Regular dict (Python 3.7+): {regular_dict}")

# deque - 双端队列
print("\n=== deque ===")
dq = deque([1, 2, 3])
dq.append(4)      # 从右侧添加
dq.appendleft(0)  # 从左侧添加
print(f"Deque after appends: {list(dq)}")

print(f"Popped from right: {dq.pop()}")
print(f"Popped from left: {dq.popleft()}")
print(f"Deque after pops: {list(dq)}")

# 设置最大长度
dq2 = deque(maxlen=3)
dq2.extend([1, 2, 3])
print(f"Deque with maxlen=3: {list(dq2)}")
dq2.append(4)  # 自动移除最左侧元素
print(f"After appending 4: {list(dq2)}")

# namedtuple - 具名元组
print("\n=== namedtuple ===")
Point = namedtuple('Point', ['x', 'y'])
p = Point(1, 2)
print(f"Point: {p}")
print(f"x coordinate: {p.x}")
print(f"y coordinate: {p.y}")
print(f"As tuple: {tuple(p)}")

# 另一个例子
Person = namedtuple('Person', 'name age city')
person = Person('Alice', 30, 'New York')
print(f"Person: {person}")
print(f"Name: {person.name}, Age: {person.age}, City: {person.city}")
