import os
import subprocess

from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs specified specifed python file in the working directory with the optional given args ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path for the python file to run, must be relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,),
                description="Optional additional arguements used when running the python file",
            ),
        },
        required=['file_path'],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    abs_wd = os.path.abspath(working_directory)

    target_file_path = os.path.normpath(os.path.join(abs_wd, file_path))

    valid_target_dir = os.path.commonpath([abs_wd, target_file_path]) == abs_wd
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    root, extension = os.path.splitext(target_file_path)
    if not extension.lower() == ".py":
        return f'Error: "{file_path}" is not a Python file'
    command = ["python", target_file_path]
    if not args == None:
        command.extend(args)

    try:
        completed_process = subprocess.run(command, cwd=abs_wd, capture_output=True, timeout=30, text=True)
        process_summary = ""
        if not completed_process.returncode == 0:
            process_summary += f"Process exited with code {completed_process.returncode}"
        if not(len(completed_process.stdout) > 0 or len(completed_process.stderr) > 0):
            process_summary += "\nNo output produced"
        else:
            process_summary += f"\nSTDOUT: {completed_process.stdout}"
            process_summary += f"\nSTDERR: {completed_process.stderr}"
        return process_summary
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
