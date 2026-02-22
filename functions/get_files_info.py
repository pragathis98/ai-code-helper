import os
from google.genai import types

def get_schema():
    return types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory,directory="."):
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_abs,directory))

    if os.path.isdir(target_dir) == False:
        return f'Error: "{directory}" is not a directory'

    if is_valid_dir(working_directory_abs,target_dir) == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    dir_contents = os.listdir(target_dir)

    result_str = ""
    try:
        for content in dir_contents:
            file_path = os.path.join(target_dir,content)
            file_size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            result_str += f"- {content}: file_size={file_size}, is_dir={is_dir}\n"
    except Exception  as e:
        return f"Error: {e}"
    
    return result_str

def is_valid_dir(working_directory,target):
    return os.path.commonpath([working_directory,target]) == working_directory
    
    

    