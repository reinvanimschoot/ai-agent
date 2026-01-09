import os

from google.genai import types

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


def get_files_info(working_directory, directory="."):
    try:
        if not isinstance(directory, str):
            return f'Error: "{directory}" is not a directory'

        working_dir_abs = os.path.abspath(working_directory)

        path = os.path.join(working_dir_abs, directory)

        target_dir = os.path.normpath(path)

        # target dir does not fall under the working directory
        if not os.path.commonpath((working_dir_abs, target_dir)) == working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        contents = os.listdir(target_dir)

        content_list = []

        for item in contents:
            item_path = os.path.join(target_dir, item)

            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)

            data_string = f"- {item}: file_size={file_size}, is_dir={is_dir}"
            content_list.append(data_string)

        return "\n".join(content_list)
    except Exception as e:
        return f"Error: {e}"
