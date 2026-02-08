import os
import argparse
import sys

def list_files(path):
    """Lists files in a directory."""
    if not os.path.exists(path):
        print(f"Error: Path '{path}' does not exist.")
        sys.exit(1)
    
    if os.path.isfile(path):
         print(f"Path is a file: {path}")
         return

    print(f"Listing contents of: {path}")
    for root, dirs, files in os.walk(path):
        level = root.replace(path, '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f"{subindent}{f}")

def read_file(path):
    """Reads content from a file."""
    if not os.path.exists(path):
        print(f"Error: File '{path}' does not exist.")
        sys.exit(1)
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            print(f.read())
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

def write_file(path, content):
    """Writes content to a file. Overwrites if exists."""
    try:
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Successfully wrote to '{path}'.")
    except Exception as e:
        print(f"Error writing file: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="File Manager Tool")
    parser.add_argument('action', choices=['read', 'write', 'list'], help="Action to perform")
    parser.add_argument('--path', required=True, help="Path to the file or directory")
    parser.add_argument('--content', help="Content to write (required for 'write' action)")

    args = parser.parse_args()

    if args.action == 'list':
        list_files(args.path)
    elif args.action == 'read':
        read_file(args.path)
    elif args.action == 'write':
        if args.content is None:
            print("Error: --content is required for write action")
            sys.exit(1)
        write_file(args.path, args.content)

if __name__ == "__main__":
    main()
