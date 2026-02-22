from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

GET_FILES_INFO_SCHEMA  = types.FunctionDeclaration(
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

#def get_file_content(working_directory, file_path):
GET_FILE_CONTENT_SCHEMA = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the specified file and return the file content as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={    
            "working_directory" : types.Schema(
                type=types.Type.STRING,
                description="relative path of working directory",
            ),
            "file_path" : types.Schema(
            type=types.Type.STRING,
            description="relative file path including file name or only with file name which avialble in workin directory",
            ),
        },
        required=["working_directory","file_path"]
    )
)

#def write_file(working_directory, file_path, content):
WRITE_FILE_SCHEMA= types.FunctionDeclaration(
    name="write_file",
    description="write in a specified file or create new file with content as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory" : types.Schema(
                type=types.Type.STRING,
                description="relative path of working directory",
            ),
            "file_path" : types.Schema(
            type=types.Type.STRING,
            description="relative file path including file name or only with file name which avialble in workin directory",
            ),
            "content" : types.Schema(
                type=types.Type.STRING,
                description="file content which you want it be replaced"
            ),
        },
        required=["working_directory","file_path","content"]
    )
)

#def run_python_file(working_directory, file_path, args=None):
RUN_PYTHON_FILE= types.FunctionDeclaration(
    name="run_python_file",
    description="Execute python file and capture result as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory" : types.Schema(
                type=types.Type.STRING,
                description="relative path of working directory",
            ),
            "file_path" : types.Schema(
            type=types.Type.STRING,
            description="relative file path including file name or only with file name which avialble in workin directory",
            ),
            "args" : types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="List of string which will used to as args to python file execution"
            ),
        },
        required=["working_directory","file_path"]
    )
)

function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

def get_available_function():
    return types.Tool(function_declarations=[GET_FILES_INFO_SCHEMA,GET_FILE_CONTENT_SCHEMA,WRITE_FILE_SCHEMA,RUN_PYTHON_FILE],)

def call_function(function_call,verbose=False):

    function_name  =function_call.name or ""

    if not function_name in function_map:
        return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                    )
                ],
            )
    
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")
    
    function_result=function_map[function_name](**(args))
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

