import os
from google.genai import types

def write_file(file_path, content, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    with open(full_path, "w") as f:
        f.write(content)
    return f"File written to {file_path}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING),
            "content": types.Schema(type=types.Type.STRING),
        },
        required=["file_path", "content"],
    ),
)
