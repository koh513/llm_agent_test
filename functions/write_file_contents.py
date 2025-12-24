import os
from google import genai
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified content to specifed file in the working directory, provides contests up to a maximum of 10000 characters ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path for the file to write the given content to, must be relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to write to the specified file",
            ),
        },
        required=['file_path','content'],
    ),
)

def write_file(working_directory, file_path, content):
    abs_wd = os.path.abspath(working_directory)

    target_file_path = os.path.normpath(os.path.join(abs_wd, file_path))

    valid_target_dir = os.path.commonpath([abs_wd, target_file_path]) == abs_wd
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    parent_dir = os.path.dirname(target_file_path)
    os.makedirs(parent_dir, exist_ok=True)
    try:
        with open(target_file_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"Error: {e}"
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'