import subprocess
import os
from google.genai import types

def run_python_file(file_path, args=None, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    cmd = ["python3", full_path]
    if args:
        cmd.extend(args)
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout + result.stderr

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING),
            "args": types.Schema(type=types.Type.ARRAY, items=types.Schema(type=types.Type.STRING)),
        },
        required=["file_path"],
    ),
)
