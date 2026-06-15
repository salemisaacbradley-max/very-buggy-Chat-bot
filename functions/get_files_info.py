import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    abs_path_to_wd = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_to_wd, directory))
    valid_target_dir = os.path.commonpath([abs_path_to_wd, target_dir]) == abs_path_to_wd
    if valid_target_dir == False:
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    elif os.path.isdir(directory) == False:
        return (f'Error: "{directory}" is not a directory')
    else:
        return f'Success: "{directory}" is within the working directory'
    