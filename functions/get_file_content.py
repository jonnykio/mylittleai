import os
from config import MAX_FILE_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        # Resolve base and target paths
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Ensure target_path is inside working_dir_abs
        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return (
                f'Error: Cannot read "{file_path}" as it is outside the '
                "permitted working directory"
            )

        # Ensure it's a regular file
        if not os.path.isfile(target_path):
            return (
                f'Error: File not found or is not a regular file: "{file_path}"'
            )

        content = ""
        with open(target_path, "r", encoding="utf-8", errors="replace") as f:
            # Read up to MAX_FILE_CHARS
            content = f.read(MAX_FILE_CHARS)
            # Check if file is larger than limit
            if f.read(1):
                content += (
                    f'[...File "{file_path}" truncated at '
                    f"{MAX_FILE_CHARS} characters]"
                )

        return content

    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file relative to the working directory, truncated at the character limit",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
