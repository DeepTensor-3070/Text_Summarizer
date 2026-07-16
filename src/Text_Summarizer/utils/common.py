import os
import yaml
from pathlib import Path
from typing import Any

from box import ConfigBox
from box.exceptions import BoxValueError

from src.Text_Summarizer.logging import logger


def read_yaml(path_to_yaml: Path) -> ConfigBox:
    """
    Reads a YAML file and returns a ConfigBox object.

    Args:
        path_to_yaml (Path): Path to the YAML file.

    Returns:
        ConfigBox: YAML content wrapped in ConfigBox.
    """
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"YAML file {path_to_yaml} loaded successfully.")
            return ConfigBox(content)

    except BoxValueError as e:
        logger.error(f"Error occurred while reading YAML file: {e}")
        raise ValueError(f"Error occurred while reading YAML file: {e}")

    except Exception as e:
        logger.error(f"Unexpected error while reading YAML file: {e}")
        raise


def create_directories(path_to_directories: list, verbose: bool = True):
    """
    Creates directories if they do not already exist.

    Args:
        path_to_directories (list): List of directory paths.
        verbose (bool): Whether to log directory creation.
    """
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logger.info(f"Created directory at: {path}")


def get_size(path: Path) -> str:
    """
    Returns the file size in KB.

    Args:
        path (Path): Path to the file.

    Returns:
        str: Human-readable file size.
    """
    size_in_kb = round(os.path.getsize(path) / 1024)
    return f"~ {size_in_kb} KB"