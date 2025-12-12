import json
import os
import logging
from functools import wraps


class FileNotFound(Exception):
    """Raised when the specified file does not exist."""


class FileCorrupted(Exception):
    """Raised when the file is corrupted or cannot be read/written."""


def logged(exception_type, mode, file_name = "log.txt"):
    """
    Decorator for logging specified exceptions.

    Args:
        exception_type: Exception class to catch.
        mode (str): "console" or "file" – where to log.
    """

    def decorator(func):
        logger = logging.getLogger(func.__name__)
        logger.setLevel(logging.ERROR)

        if not logger.handlers:
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )

            if mode == "console":
                handler = logging.StreamHandler()
            elif mode == "file":
                log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), file_name)
                handler = logging.FileHandler(log_path, encoding="utf-8")
            else:
                raise ValueError("Mode must be 'console' or 'file'")

            handler.setFormatter(formatter)
            logger.addHandler(handler)

        @wraps(func)
        def inner(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exception_type as exception:
                logger.error(f"exception: {exception}")
                raise exception
        return inner

    return decorator

def log_operation(file_name = "operation.txt"):

    def decorator(func):
        """Decorator for logging successful operations."""

        @wraps(func)
        def inner(*args, **kwargs):
            logger = logging.getLogger("operations")
            logger.setLevel(logging.INFO)
            
            if not logger.handlers:
                operations_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), file_name)
                handler = logging.FileHandler(operations_path, encoding="utf-8")
                formatter = logging.Formatter(
                    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
                )
                handler.setFormatter(formatter)
                logger.addHandler(handler)

            result = func(*args, **kwargs)
            logger.info("Operation '%s' executed successfully", func.__name__)
            return result

        return inner
    
    return decorator
class JsonFileHandler:
    """
    Class for working with JSON files.
    Provides reading, writing, and appending.
    """
    @log_operation()
    @logged(FileNotFound, mode="file")
    
    def __init__(self, file_name, file_path):
        self.file_name = file_name
        self.file_path = file_path
        self.file_full_path = os.path.join(file_path, file_name)

        if not os.path.exists(self.file_full_path):
            raise FileNotFound(
                f"File {self.file_name} not found in {self.file_path}")
            
    
    @log_operation()
    @logged(FileCorrupted, mode="file")
    
    def read_file(self):
        
        """Reads and returns content from JSON file."""
        try:
            with open(self.file_full_path, "r", encoding="utf-8") as json_file:
                return json.load(json_file)

        except json.JSONDecodeError as error:
            raise FileCorrupted(
                f"{self.file_full_path} corrupted. JSON decode error: {error}"
            )

        except (IOError, PermissionError) as error:
            raise FileCorrupted(
                f"Failed to read file '{self.file_full_path}': {error}"
            )
    
    @log_operation()
    @logged(FileCorrupted, mode="file")
    
    def write_file(self, data):
        """Writes data to JSON file (overwrites previous content)."""
        try:
            with open(self.file_full_path, "w", encoding="utf-8") as json_file:
                json.dump(data, json_file, indent=4, ensure_ascii=False)

        except (IOError, PermissionError) as error:
            raise FileCorrupted(
                f"Failed to write file '{self.file_full_path}': {error}"
            )

        except TypeError as error:
            raise FileCorrupted(
                f"Unable to serialize data to JSON: {error}"
            )
    
    @log_operation()
    @logged(FileCorrupted, mode="file")
    
    def append_file(self, new_data):
        """
        Appends new data to JSON file.
        Supports both list and dictionary JSON formats.
        """
        data = self.read_file()

        if isinstance(data, list):
            if isinstance(new_data, list):
                data.extend(new_data)
            else:
                data.append(new_data)

        elif isinstance(data, dict):
            if not isinstance(new_data, dict):
                raise FileCorrupted(
                    f"Cannot append {type(new_data)} to a dictionary-based JSON.")
            data.update(new_data)

        else:
            raise FileCorrupted("Unsupported JSON structure, must be list or dictionary.")

        self.write_file(data)


def main():
    handler = JsonFileHandler("data.json", "C:/lab/lab_6")

    handler.write_file([{"name": "Vasil", "task": "task1"}])
    handler.append_file({"name": "Andrii", "task": "task2"})
    handler.append_file({"name": "Petro", "task": "task4"})
    print("Read from file:", handler.read_file())


if __name__ == "__main__":
    main()
