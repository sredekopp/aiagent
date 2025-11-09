import os
import sys
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the specified file python with optional arguments. The name of the file must use a \".py\" extension and be constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to the python file being run.",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path   = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        exe = [sys.executable, abs_file_path]
        if len(args): exe.append(*args)
        completed_process = subprocess.run(exe, capture_output=True, cwd=abs_working_dir, timeout=30)

        results = []
        if completed_process.stdout:          results.append(f"STDOUT: {completed_process.stdout}")
        if completed_process.stderr:          results.append(f"STDERR: {completed_process.stderr}")
        if completed_process.returncode != 0: results.append(f"Process exited with code {completed_process.returncode}")
        if len(results) == 0:                 results.append(f"No output produced.")

        return "\n".join(results)
    except Exception as e:
        return f"Error: executing Python file: {e}"
