from functions.get_files_info import get_files_info

def main():
    print(f"calling get_files_info(calculator,.)\n{get_files_info("calculator",".")}")
    print(f"calling get_files_info(calculator,pkg)\n{get_files_info("calculator","pkg")}")
    print(f"calling get_files_info(calculator,/bin)\n{get_files_info("calculator","/bin")}")
    print(f"calling get_files_info(calculator,/bin)\n{get_files_info("calculator","../")}")

main()