import os
from config import CHARA_LIM

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path_to_wd = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path_to_wd, file_path))
        valid_target_dir = os.path.commonpath([abs_path_to_wd, target_dir]) == abs_path_to_wd
        if valid_target_dir == False:
            #print(f"Result for {target_dir} directory")
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        elif os.path.isfile(target_dir) == False: 
            return (f'Error: File not found or is not a regular file: "{file_path}"')
        else:
            with open(target_dir, "r") as d:
                content = d.read(CHARA_LIM)
                if d.read(1):
                    content += f'[...File "{file_path}" truncated at {CHARA_LIM} characters]'
                return content
    except Exception as e:
        return f"Error: {e}"
    
