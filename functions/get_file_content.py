import os

from google.genai import types
from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads content of specifed file in the working directory, provides contests up to a maximum of 10000 characters ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path for the file to read contents of, must be relative to the working directory (default is the working directory itself)",
            ),
        },
        required=['file_path'],
    ),
)

def get_file_content(working_directory, file_path):
    abs_wd = os.path.abspath(working_directory)

    target_file_path = os.path.normpath(os.path.join(abs_wd, file_path))

    valid_target_dir = os.path.commonpath([abs_wd, target_file_path]) == abs_wd
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    except Exception as e:
        return f"Error: {e}"