import os
from functions.get_files_info import is_valid_dir   

def write_file(working_directory, file_path, content):
    
    working_directory_abs = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory_abs,file_path))

    if is_valid_dir(working_directory_abs,file_path) == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(file_path) == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    try:
        directory = os.path.dirname(file_path)
        os.makedirs(name=directory,exist_ok=True)
    except FileExistsError as e:
        pass

    try:
        with open(file=file_path,mode="w") as file:
            file.write(content)
    except Exception as e:
        return f'Error: ',e
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'