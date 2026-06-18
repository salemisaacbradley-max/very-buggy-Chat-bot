import os
import subprocess
from config import TIME_OUT
from google.genai import types

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path_to_exe = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path_to_exe, file_path))
        valid_target_dir = os.path.commonpath([abs_path_to_exe, target_file]) == abs_path_to_exe
        if valid_target_dir == False:
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        elif os.path.isfile(target_file) == False:
            return (f'Error: "{file_path}" does not exist or is not a regular file')
        elif not target_file.endswith(".py"):
            return (f'Error: "{file_path}" is not a Python file')
        else:
            command = ["python", target_file]
            if args:
                command.extend(args)
            complete = subprocess.run(
                command, 
                cwd=working_directory, 
                capture_output=True, 
                text=True,
                timeout=TIME_OUT)
            if complete.returncode != 0:
                return f"Process exited with code {complete.returncode}"
            elif complete.stdout == None and complete.stderr == None:
                return "No output produced"
            else:
                output = []
                stdout = f"STDOUT: \n{complete.stdout}"
                stderr = f"STDERR: \n{complete.stderr}"
                if complete.stdout:
                    output.append(stdout)
                if complete.stderr:
                    output.append(stderr)
                return "\n".join(output)
    except Exception as e:
        return f"Error: executing file {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file that is within the working dictionary or subdictionaries of the working dictionary",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="optional modifiers to mutate the result"
            ),
        },
    required=["file_path"]
    ),
)  