#!/usr/bin/env python3
# 待办事项应用

import json
import os

TODO_FILE = 'todos.json'

def load_todos():
    """从文件加载待办事项"""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_todos(todos):
    """保存待办事项到文件"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

def add_todo(todos):
    """添加新的待办事项"""
    todo = input("Enter todo: ").strip()
    if todo:
        todos.append({"task": todo, "completed": False})
        save_todos(todos)
        print("Todo added successfully!")
    else:
        print("Todo cannot be empty!")

def view_todos(todos):
    """查看所有待办事项"""
    if not todos:
        print("No todos found!")
        return
    
    print("\nTodo List:")
    for i, todo in enumerate(todos, 1):
        status = "[x]" if todo["completed"] else "[ ]"
        print(f"{i}. {status} {todo['task']}")

def mark_completed(todos):
    """标记待办事项为已完成"""
    if not todos:
        print("No todos found!")
        return
    
    view_todos(todos)
    try:
        todo_num = int(input("Enter todo number: ")) - 1
        if 0 <= todo_num < len(todos):
            todos[todo_num]["completed"] = True
            save_todos(todos)
            print("Todo marked as completed!")
        else:
            print("Invalid todo number!")
    except ValueError:
        print("Please enter a valid number!")

def delete_todo(todos):
    """删除待办事项"""
    if not todos:
        print("No todos found!")
        return
    
    view_todos(todos)
    try:
        todo_num = int(input("Enter todo number: ")) - 1
        if 0 <= todo_num < len(todos):
            deleted_todo = todos.pop(todo_num)
            save_todos(todos)
            print(f"Todo '{deleted_todo['task']}' deleted successfully!")
        else:
            print("Invalid todo number!")
    except ValueError:
        print("Please enter a valid number!")

def main():
    """主函数"""
    todos = load_todos()
    
    while True:
        print("\nTodo List Application")
        print("1. Add todo")
        print("2. View todos")
        print("3. Mark todo as completed")
        print("4. Delete todo")
        print("5. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            add_todo(todos)
        elif choice == '2':
            view_todos(todos)
        elif choice == '3':
            mark_completed(todos)
        elif choice == '4':
            delete_todo(todos)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
