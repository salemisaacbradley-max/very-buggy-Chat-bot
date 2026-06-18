import os
from google.genai import types

def get_files_info(working_directory: str, directory: str = ".") -> str:
    abs_path_to_wd = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_to_wd, directory))
    valid_target_dir = os.path.commonpath([abs_path_to_wd, target_dir]) == abs_path_to_wd
    if valid_target_dir == False:
        print(f"Result for {target_dir} directory")
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    elif os.path.isdir(target_dir) == False:
        print(f"Result for {target_dir} directory")
        return (f'Error: "{directory}" is not a directory')
    else:
        dir_list = os.listdir(target_dir)
        result = []
        for item in dir_list:
            full_path = os.path.join(target_dir, item)
            name = f"{item}"
            size = os.path.getsize(full_path)
            is_dir = os.path.isdir(full_path)
            placeholder = f"- {name}: file_size={size} bytes, is_dir={is_dir}"
            result.append(placeholder)
        all_together = "\n".join(result)
        print(f"Result for {target_dir} directory")
        print(all_together)
        return all_together
        #return f'Success: "{target_dir}" is within the working directory'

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
