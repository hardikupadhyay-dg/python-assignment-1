import os
import sys

def print_dir_tree(path, indent=""):
    """Recursively print directory tree."""
    try:
        items = os.listdir(path)
    except PermissionError:
        print(indent + "[Permission Denied]")
        return

    for index, item in enumerate(items):
        item_path = os.path.join(path, item)
        is_last = index == len(items) - 1

        # Choose tree branch style
        prefix = "└── " if is_last else "├── "
        print(indent + prefix + item)

        # If directory, recurse
        if os.path.isdir(item_path):
            extension = "    " if is_last else "│   "
            print_dir_tree(item_path, indent + extension)


if __name__ == "__main__":
    # If no argument given, use current directory
    if len(sys.argv) < 2:
        directory = os.getcwd()
    else:
        directory = sys.argv[1]

    print(f"Directory tree for: {directory}\n")
    print_dir_tree(directory)

#got the syntax to print the directory tree from chatgpt
