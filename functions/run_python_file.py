import os
from functions.get_files_info import is_valid_dir
import subprocess

def run_python_file(working_directory, file_path, args=None):

    file =  file_path
    working_directory_abs = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_directory_abs,file_path))

    if is_valid_dir(working_directory_abs,file_path) == False:
        return f'Error: Cannot execute "{file}" as it is outside the permitted working directory'
    
    if os.path.isfile(file_path) == False:
        return f'Error: "{file}" does not exist or is not a regular file'

    if not file_path.endswith(".py"):
        return f'Error: "{file}" is not a Python file'
    
    try:
        command = ["python", file_path]
        if args != None:
            command.extend(args)
        process = subprocess.run(command,capture_output=True,text=True,timeout=30)
    except Exception as e:
        return f"Error: executing Python file: {e}"

    if process.returncode != 0:
        return f"Process exited with code {process.returncode}"

    if process.stdout != None and len(process.stdout.strip()) != 0:
        return f"STDOUT: {process.stdout}"
    
    if process.stderr !=None and len(process.stderr.strip()) != 0:
        return f"STDERR: {process.stderr}"

    return "No output produced"
