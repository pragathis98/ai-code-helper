import os
from functions.get_files_info import is_valid_dir
from config import MAX_CHARS

def get_file_content(working_directory, file_path):

    working_directory_abs = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory_abs,file_path))
    
    if is_valid_dir(working_directory_abs,file_path) == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isfile(file_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    content = ""
    try:
        with open(file=file_path,mode="r") as file:
            content += file.read(10000)

            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return "ERROR: ",e
    
    return content
    
