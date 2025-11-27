#!/usr/bin/env python3
"""
Script to create the FastAPI backend directory structure as defined in scratchpad.md
Run this from the FastAPI_backend directory.
"""

import os
from pathlib import Path

# Base directory (where this script is run from)
BASE_DIR = Path(__file__).parent

# Directory structure with files
STRUCTURE = {
    "app": {
        "__init__.py": None,
        "main.py": None,
        "core": {
            "__init__.py": None,
            "config.py": None,
            "db.py": None,
            "security.py": None,
        },
        "api": {
            "__init__.py": None,
            "deps.py": None,
            "v1": {
                "__init__.py": None,
                "router.py": None,
                "auth.py": None,
                "users.py": None,
                "recommendations.py": None,
            },
        },
        "models": {
            "__init__.py": None,
            "base.py": None,
            "auth.py": None,
            "user.py": None,
            "recommendation.py": None,
        },
        "schemas": {
            "__init__.py": None,
            "auth.py": None,
            "user.py": None,
            "recommendation.py": None,
        },
        "repositories": {
            "__init__.py": None,
            "auth.py": None,
            "user.py": None,
            "recommendation.py": None,
        },
        "services": {
            "__init__.py": None,
            "auth.py": None,
            "user.py": None,
            "recommendation.py": None,
        },
    },
    "tests": {
        "__init__.py": None,
        "conftest.py": None,
        "core": {
            "__init__.py": None,
            "test_config.py": None,
            "test_db.py": None,
        },
    },
}


def create_structure(base_path: Path, structure: dict):
    """Recursively create directories and files from structure dict."""
    for name, content in structure.items():
        current_path = base_path / name
        
        if content is None:
            # It's a file
            current_path.parent.mkdir(parents=True, exist_ok=True)
            if not current_path.exists():
                current_path.touch()
                print(f"Created file: {current_path}")
            else:
                print(f"File already exists: {current_path}")
        elif isinstance(content, dict):
            # It's a directory
            current_path.mkdir(parents=True, exist_ok=True)
            print(f"Created directory: {current_path}")
            # Recursively create contents
            create_structure(current_path, content)
        else:
            # Unexpected type
            print(f"Warning: Unexpected content type for {name}")


def main():
    """Main function to create the project structure."""
    print("Creating FastAPI backend directory structure...")
    print(f"Base directory: {BASE_DIR.absolute()}\n")
    
    create_structure(BASE_DIR, STRUCTURE)
    
    print("\n✅ Directory structure created successfully!")
    print("\nNote: All Python files are empty placeholders.")
    print("You can now start implementing the modules.")


if __name__ == "__main__":
    main()