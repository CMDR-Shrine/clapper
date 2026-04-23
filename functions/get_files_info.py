from google.genai import types
import os

def get_files_info(working_directory, directory="."):
    working_abs_realpath = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_abs_realpath, directory))
    valid_common_path = os.path.commonpath([working_abs_realpath, target_dir]) == working_abs_realpath
    if not valid_common_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory' 
    dir_info = []
    try:
        for i in os.listdir(target_dir):
            i_path = os.path.join(target_dir, i)
            output_string = f"- {i}: file_size={os.path.getsize(i_path)} bytes, is_dir={os.path.isdir(i_path)}" 
            dir_info.append(output_string)
    except:
        return f"Error, check your pathing, one or more os syscall failed"
    return "\n".join(dir_info)

# function declaration for llm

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

