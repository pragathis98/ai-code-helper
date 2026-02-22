from functions.run_python_file import run_python_file

def main():
    print(f"calling run_python_file(calculator,main.py)\n{run_python_file("calculator","main.py")}")
    print(f"calling run_python_file(calculator,main.py,[3+5])\n{run_python_file("calculator","main.py",["3 + 5"])}")
    print(f"calling run_python_file(calculator,tests.py)\n{run_python_file("calculator","tests.py")}")
    print(f"calling run_python_file(calculator,../main.py)\n{run_python_file("calculator","../main.py")}")
    print(f"calling run_python_file(calculator,nonexistent.py)\n{run_python_file("calculator","nonexistent.py")}")
    print(f"calling run_python_file(calculator,lorem.txt)\n{run_python_file("calculator","lorem.txt")}")
    
main()