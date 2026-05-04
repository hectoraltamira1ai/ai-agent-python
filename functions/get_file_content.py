import os
from google.genai import types

def get_file_content(file_path, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    with open(full_path, "r") as f:
        return f.read()

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING),
        },
        required=["file_path"],
    ),
)
