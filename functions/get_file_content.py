import os

from google.genai import types

from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of a file in text format.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a file, relative to the working directory",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    try:
        if not isinstance(file_path, str):
            return f'Error: "{file_path}" is not a file_path'

        working_dir_abs = os.path.abspath(working_directory)

        path = os.path.join(working_dir_abs, file_path)

        target_dir = os.path.normpath(path)

        # target dir does not fall under the working directory
        if not os.path.commonpath((working_dir_abs, target_dir)) == working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir) as f:
            file_content = f.read(MAX_CHARS)

            if f.read(1):
                file_content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

            return file_content
    except Exception as e:
        return f"Error: {e}"
