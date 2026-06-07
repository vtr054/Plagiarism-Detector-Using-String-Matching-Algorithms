import os

def read_file(file_path: str) -> str:
    """
    Safely reads the content of a file.
    Handles FileNotFoundError and tries multiple encodings (utf-8, cp1252/latin-1).
    
    Args:
        file_path (str): Path to the target file.
        
    Returns:
        str: The content of the file.
        
    Raises:
        FileNotFoundError: If the file does not exist.
        IOError: If the file cannot be read.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Error: The file at '{file_path}' was not found.")
        
    encodings = ['utf-8', 'cp1252', 'latin-1']
    for encoding in encodings:
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                return file.read()
        except UnicodeDecodeError:
            continue
            
    # If all encodings fail, try reading with ignore error handler
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
            return file.read()
    except Exception as e:
        raise IOError(f"Error: Could not read file '{file_path}' due to encoding/IO error: {e}")
