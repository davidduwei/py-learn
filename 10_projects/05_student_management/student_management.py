#!/usr/bin/env python3
# 学生管理系统

import json
import os

STUDENTS_FILE = 'students.json'

def load_students():
    """从文件加载学生信息"""
    if os.path.exists(STUDENTS_FILE):
        try:
            with open(STUDENTS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}

def save_students(students):
    """保存学生信息到文件"""
    with open(STUDENTS_FILE, 'w') as f:
        json.dump(students, f, indent=2)

def add_student(students):
    """添加学生信息"""
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty!")
        return
    
    if student_id in students:
        print("Student with this ID already exists!")
        return
    
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty!")
        return
    
    try:
        age = int(input("Enter student age: ").strip())
        if age < 0:
            print("Age cannot be negative!")
            return
    except ValueError:
        print("Invalid age! Please enter a number.")
        return
    
    grade = input("Enter student grade: ").strip()
    if not grade:
        print("Student grade cannot be empty!")
        return
    
    students[student_id] = {
        "name": name,
        "age": age,
        "grade": grade
    }
    save_students(students)
    print("Student added successfully!")

def view_all_students(students):
    """查看所有学生信息"""
    if not students:
        print("No students found!")
        return
    
    print("\nStudents:")
    for student_id, info in students.items():
        print(f"ID: {student_id}, Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")

def search_student(students):
    """按ID查找学生"""
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty!")
        return
    
    if student_id in students:
        info = students[student_id]
        print("\nStudent found:")
        print(f"ID: {student_id}, Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")
    else:
        print("Student not found!")

def update_student(students):
    """更新学生信息"""
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty!")
        return
    
    if student_id not in students:
        print("Student not found!")
        return
    
    print("\nCurrent student information:")
    info = students[student_id]
    print(f"ID: {student_id}, Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")
    
    # 更新信息
    name = input("Enter new name (press enter to keep current): ").strip()
    if name:
        students[student_id]['name'] = name
    
    age_input = input("Enter new age (press enter to keep current): ").strip()
    if age_input:
        try:
            age = int(age_input)
            if age < 0:
                print("Age cannot be negative!")
                return
            students[student_id]['age'] = age
        except ValueError:
            print("Invalid age! Please enter a number.")
            return
    
    grade = input("Enter new grade (press enter to keep current): ").strip()
    if grade:
        students[student_id]['grade'] = grade
    
    save_students(students)
    print("Student information updated successfully!")

def delete_student(students):
    """删除学生信息"""
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty!")
        return
    
    if student_id in students:
        del students[student_id]
        save_students(students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")

def main():
    """主函数"""
    students = load_students()
    
    while True:
        print("\nStudent Management System")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student by ID")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_all_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            update_student(students)
        elif choice == '5':
            delete_student(students)
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
