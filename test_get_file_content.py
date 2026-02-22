from functions.get_file_content import get_file_content

def main():
    print(f"calling get_file_content(calculator,lorem.txt)\n{get_file_content("calculator","lorem.txt")}")
    print(f"calling get_file_content(calculator,pkg/calculator.py)\n{get_file_content("calculator","main.py")}")
    print(f"calling get_file_content(calculator,pkg/calculator.py)\n{get_file_content("calculator","pkg/calculator.py")}")
    print(f"calling get_file_content(calculator,bin/cat)\n{get_file_content("calculator","/bin/cat")}")
    print(f"calling get_file_content(calculator,pkg/does_not_exist.py)\n{get_file_content("calculator","pkg/does_not_exist.py")}")
    
main()