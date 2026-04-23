from google.genai import types
import os



def write_file(working_directory, file_path, content):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)
        with open(abs_file_path, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: writing to file: {e}"



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="you can write into a given file within root dir and below. just specify file_path and then append content string",
    parameters=types.Schema(
        required= ["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="specify in unix form the file path, will make dirs automatically if they dont exist"
                ),

            "content": types.Schema(
                type=types.Type.STRING,
                description="fill this with the raw content with wich you wish to fill the file with."
                ),
        },
    ),
)
