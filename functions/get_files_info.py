import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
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

def get_files_info(working_directory, directory="."):
    abs_wd = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(abs_wd, directory))
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    # Will be True or False
    valid_target_dir = os.path.commonpath([abs_wd, target_dir]) == abs_wd
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    directory_info = ""
    try:
        for directoryItem in os.listdir(target_dir):
            di_path = os.path.join(target_dir, directoryItem)
            item_size = os.path.getsize(di_path)
            directory_info += f"- {directoryItem}: file size={item_size} bytes, is_dir={os.path.isdir(di_path)}\n"

    except Exception as e:
        return f"Error: {e}"
    
    return directory_info