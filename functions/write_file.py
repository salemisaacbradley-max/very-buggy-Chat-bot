import os
from google.genai import types
def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_path_to_wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path_to_wd, file_path))
        valid_target_dir = os.path.commonpath([abs_path_to_wd, target_dir]) == abs_path_to_wd
        if valid_target_dir == False:
            return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        elif os.path.isdir(target_dir) == True:
            return (f'Error: Cannot write to "{file_path}" as it is a directory')
        else:
            os.makedirs(os.path.normpath(os.path.dirname(target_dir)), exist_ok=True)
            with open(target_dir, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write in or over a specific file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file that is within the working dictionary or subdictionaries of the working dictionary",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="the characters that are to be written into the file"
            )
        },
    required=["file_path", "content"]
    ),
)  