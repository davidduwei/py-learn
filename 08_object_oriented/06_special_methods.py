# 特殊方法

class Vector:
    """向量类"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    # 字符串表示方法
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    # 官方字符串表示方法
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    # 加法运算符重载
    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    # 减法运算符重载
    def __sub__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented
    
    # 乘法运算符重载
    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented
    
    # 长度计算
    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5
    
    # 相等性比较
    def __eq__(self, other):
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return False
    
    # 小于比较
    def __lt__(self, other):
        if isinstance(other, Vector):
            return abs(self) < abs(other)
        return NotImplemented
    
    # 容器大小
    def __len__(self):
        return 2
    
    # 索引访问
    def __getitem__(self, index):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        raise IndexError("Vector index out of range")

# 创建向量
v1 = Vector(3, 4)
v2 = Vector(1, 2)

# 测试特殊方法
print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v1 + v2}")
print(f"v1 - v2: {v1 - v2}")
print(f"v1 * 2: {v1 * 2}")
print(f"|v1|: {abs(v1)}")
print(f"v1 == v2: {v1 == v2}")
print(f"v1 < v2: {v1 < v2}")
print(f"Length of v1: {len(v1)}")
print(f"v1[0]: {v1[0]}, v1[1]: {v1[1]}")
