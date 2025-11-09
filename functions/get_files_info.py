import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Returns a dictionary of file name in the specified directory, along with their sizes and whether or not it is a directory. The files to list are constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_dir_path = os.path.abspath(os.path.join(working_directory, directory))
    
    if not abs_dir_path.startswith(abs_working_dir):
        return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(abs_dir_path):
        return f'    Error: "{directory}" is not a directory'

    contents = ""
    for item in  os.listdir(abs_dir_path):
        abs_item = os.path.join(abs_dir_path, item)
        size = os.path.getsize(abs_item)
        isdir = os.path.isdir(abs_item)
        contents += f" - {item}: file_size={size}, is_dir={isdir}\n"
#        contents.append({item : {"file_size" : size, "is_dir" : isdir}})
#        contents.append({item : f"file_size={size}, is_dir={isdir}"})
    
    return contents

