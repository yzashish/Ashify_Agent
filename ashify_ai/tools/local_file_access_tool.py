# -*- coding: utf-8 -*-
"""
__version__ = "1.0.0"
__description__ = "A tool for accessing the local file system to read, write, and list files."
__author__ = "Jules"
"""

from crewai.tools import BaseTool
import os
from typing import Optional

class LocalFileAccessTool(BaseTool):
    """A tool for performing basic file operations on the local file system.

    This tool allows agents to read from, write to, and list the contents of
    directories on the local machine. It provides a safe wrapper around common
    `os` and file I/O operations.

    Attributes:
        name (str): The name of the tool.
        description (str): A description of the tool's capabilities.
    """
    name: str = "Local File Access"
    description: str = "Reads, writes, or lists files and directories on the local file system."

    def _run(self, operation: str, path: str, content: Optional[str] = None) -> str:
        """Executes a file operation based on the provided arguments.

        Args:
            operation (str): The file operation to perform. Must be one of
                             'read', 'write', or 'list'.
            path (str): The file or directory path to operate on.
            content (Optional[str]): The text content to write to the file.
                                     Only used with the 'write' operation.

        Returns:
            str: The result of the operation. For 'read', it's the file content.
                 For 'write', it's a success message. For 'list', it's the
                 directory listing. Returns an error message on failure.
        """
        try:
            if operation == "read":
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
            elif operation == "write":
                if content is None:
                    return "Error: 'content' argument is required for 'write' operation."
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)
                return f"Successfully wrote to {path}"
            elif operation == "list":
                return "\n".join(os.listdir(path))
            else:
                return "Error: Invalid operation. Must be 'read', 'write', or 'list'."
        except FileNotFoundError:
            return f"Error: The path '{path}' was not found."
        except Exception as e:
            return f"An unexpected error occurred: {e}"