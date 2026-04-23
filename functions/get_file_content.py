from google.genai import types
import os

def get_file_content(working_directory, file_path):
    # check if filepath inside working dir
    try:
        working_abs_realpath = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_abs_realpath, file_path))
        valid_common_path = os.path.commonpath([working_abs_realpath, target_file]) == working_abs_realpath
        if not valid_common_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" is not a file' 

        # now to read the damn file
        MAX_CHARS = 10000
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            #if too big
            if f.read(MAX_CHARS + 1) != "":
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    except Exception as e:
        return f"Error: whoops something went wrong, {e}"





    return file_content_string


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="returns a string of a specified files content. output max 10000 characters. will tell you if there is more than that though ",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="direct filepath with with you wish view contents of file",
            ),
        },
    ),
)


