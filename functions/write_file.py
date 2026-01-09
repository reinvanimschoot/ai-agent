import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a file to be written or overwritten, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    try:
        # target path is not a string
        if not isinstance(file_path, str):
            return f'Error: "{file_path}" is not a file_path'

        working_dir_abs = os.path.abspath(working_directory)

        path = os.path.join(working_dir_abs, file_path)

        target_path = os.path.normpath(path)

        # target path does not fall under the working directory
        if not os.path.commonpath((working_dir_abs, target_path)) == working_dir_abs:
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

        # target path is not a file but a directory
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(target_path)

        os.makedirs(parent_dir, exist_ok=True)

        with open(target_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
