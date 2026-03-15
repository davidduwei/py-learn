# 继承

class Person:
    """人员基类"""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        return f"Hello, my name is {self.name}."

class Student(Person):
    """学生子类"""
    
    def __init__(self, name, age, student_id):
        # 调用父类的初始化方法
        super().__init__(name, age)
        self.student_id = student_id
        self.courses = []
    
    def enroll_course(self, course):
        self.courses.append(course)
        return f"Enrolled in {course}"
    
    # 重写父类方法
    def greet(self):
        return f"Hello, my name is {self.name} and I'm a student."

class Teacher(Person):
    """教师子类"""
    
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject
    
    def teach(self):
        return f"Teaching {self.subject}"

# 创建对象
student = Student("Alice", 18, "S12345")
teacher = Teacher("Bob", 40, "Mathematics")

# 调用方法
print(student.greet())
print(student.enroll_course("Physics"))
print(teacher.greet())
print(teacher.teach())

# 检查继承关系
print(f"Is student a Person? {isinstance(student, Person)}")
print(f"Is teacher a Person? {isinstance(teacher, Person)}")
print(f"Is student a Student? {isinstance(student, Student)}")
print(f"Is teacher a Student? {isinstance(teacher, Student)}")
