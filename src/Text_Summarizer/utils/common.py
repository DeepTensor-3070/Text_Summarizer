import os
from box.exceptions import BoxValueError
import yaml
import Text_Summarizer.logging as logging
from ensure import ensure_annotations
from box import ConfigBox
from pathlib import Path
from typing import Any

@ensure_annotations
def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """
    Reads a yaml file and returns a ConfigBox object.

    Args:
        path_to_yaml (Path): Path to the yaml file.
    """
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
            logging.getLogger("text_summarizer_logger").info(f"YAML file {path_to_yaml} read successfully.")
            return ConfigBox(content)
    except BoxValueError as e:
        logging.getLogger("text_summarizer_logger").error(f"Error occurred while reading YAML file: {e}")
        raise ValueError(f"Error occurred while reading YAML file: {e}")
    except Exception as e:
        logging.getLogger("text_summarizer_logger").error(f"Error occurred while reading YAML file: {e}")
        raise e
    

@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):
    """
    Creates directories if they don't exist.

    Args:
        path_to_directories (list): List of directory paths to create.
        verbose (bool): If True, logs the creation of directories.
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logging.getLogger("text_summarizer_logger").info(f"Directory created at: {path}")

@ensure_annotations
def get_size(path: Path) -> str:
    """
    Returns the size of the file or directory at the given path in a human-readable format.

    Args:
        path (Path): Path to the file or directory.
    """
    size_in_bytes = os.path.getsize(path)
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_in_bytes < 1024:
            return f"{size_in_bytes:.2f} {unit}"
        size_in_bytes /= 1024