import os
from google.genai import types

def get_files_info(directory=".", working_directory="."):
    full_path = os.path.join(working_directory, directory)
    try:
        files = os.listdir(full_path)
        return "\n".join(files)
    except Exception as e:
        return str(e)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(type=types.Type.STRING),
        },
    ),
)
