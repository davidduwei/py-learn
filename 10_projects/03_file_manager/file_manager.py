#!/usr/bin/env python3
# 文件管理器

import os
import shutil

def list_directory():
    """列出目录内容"""
    current_dir = os.getcwd()
    print(f"Current directory: {current_dir}")
    print("Directory contents:")
    try:
        items = os.listdir('.')
        for item in items:
            if os.path.isdir(item):
                print(f"- {item}/")
            else:
                print(f"- {item}")
    except Exception as e:
        print(f"Error: {e}")

def create_directory():
    """创建新目录"""
    dir_name = input("Enter directory name: ").strip()
    if dir_name:
        try:
            os.makedirs(dir_name, exist_ok=True)
            print("Directory created successfully!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Directory name cannot be empty!")

def create_file():
    """创建新文件"""
    file_name = input("Enter file name: ").strip()
    if file_name:
        try:
            content = input("Enter file content: ")
            with open(file_name, 'w') as f:
                f.write(content)
            print("File created successfully!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("File name cannot be empty!")

def view_file():
    """查看文件内容"""
    file_name = input("Enter file name: ").strip()
    if file_name:
        try:
            if os.path.exists(file_name) and os.path.isfile(file_name):
                with open(file_name, 'r') as f:
                    content = f.read()
                print("File content:")
                print(content)
            else:
                print("File does not exist or is not a file!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("File name cannot be empty!")

def copy_file():
    """复制文件"""
    src = input("Enter source file: ").strip()
    dst = input("Enter destination: ").strip()
    if src and dst:
        try:
            if os.path.exists(src) and os.path.isfile(src):
                shutil.copy2(src, dst)
                print("File copied successfully!")
            else:
                print("Source file does not exist or is not a file!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Source and destination cannot be empty!")

def move_file():
    """移动文件"""
    src = input("Enter source file: ").strip()
    dst = input("Enter destination: ").strip()
    if src and dst:
        try:
            if os.path.exists(src):
                shutil.move(src, dst)
                print("File moved successfully!")
            else:
                print("Source does not exist!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Source and destination cannot be empty!")

def delete_file():
    """删除文件/目录"""
    path = input("Enter file/directory name: ").strip()
    if path:
        try:
            if os.path.exists(path):
                if os.path.isdir(path):
                    shutil.rmtree(path)
                    print("Directory deleted successfully!")
                else:
                    os.remove(path)
                    print("File deleted successfully!")
            else:
                print("File/directory does not exist!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("File/directory name cannot be empty!")

def rename_file():
    """重命名文件/目录"""
    old_name = input("Enter old name: ").strip()
    new_name = input("Enter new name: ").strip()
    if old_name and new_name:
        try:
            if os.path.exists(old_name):
                os.rename(old_name, new_name)
                print("File/directory renamed successfully!")
            else:
                print("File/directory does not exist!")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print("Old and new names cannot be empty!")

def main():
    """主函数"""
    while True:
        print("\nFile Manager")
        print("1. List directory contents")
        print("2. Create directory")
        print("3. Create file")
        print("4. View file content")
        print("5. Copy file")
        print("6. Move file")
        print("7. Delete file/directory")
        print("8. Rename file/directory")
        print("9. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            list_directory()
        elif choice == '2':
            create_directory()
        elif choice == '3':
            create_file()
        elif choice == '4':
            view_file()
        elif choice == '5':
            copy_file()
        elif choice == '6':
            move_file()
        elif choice == '7':
            delete_file()
        elif choice == '8':
            rename_file()
        elif choice == '9':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
