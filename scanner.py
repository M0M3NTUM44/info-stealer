# scanner.py - File system scanner (recursive, respecting depth & extensions)
import os
import glob
from pathlib import Path

def expand_path(path):
    """Expand user (~) and environment variables (%VAR% on Windows)"""
    return os.path.expanduser(os.path.expandvars(path))

def list_files_recursive(root_path, max_depth, allowed_extensions, current_depth=0):
    """
    Recursively yield files under root_path up to max_depth.
    Only files with extension in allowed_extensions are yielded.
    """
    if current_depth > max_depth:
        return
    root = Path(expand_path(root_path))
    if not root.exists():
        return
    try:
        for item in root.iterdir():
            if item.is_file():
                if item.suffix.lower() in allowed_extensions:
                    yield str(item)
            elif item.is_dir() and current_depth < max_depth:
                yield from list_files_recursive(item, max_depth, allowed_extensions, current_depth + 1)
    except (PermissionError, OSError):
        # Skip directories we cannot read
        pass

def scan_known_paths(paths_list):
    """Scan a list of paths (supports wildcards) and return existing files."""
    files_found = []
    for pattern in paths_list:
        expanded = expand_path(pattern)
        matched = glob.glob(expanded, recursive=True)
        for f in matched:
            if os.path.isfile(f):
                files_found.append(f)
    return files_found