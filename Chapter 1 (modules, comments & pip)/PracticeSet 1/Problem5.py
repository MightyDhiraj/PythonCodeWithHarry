# Lable the program written in problem 4 with comments.
# Answer:


# It was already labeled with comments. And the extra usage method comment is also added.

# Run: Problem4.py [directory_path]
# Omitting the path lists the current directory.

import os
import sys
def main():
    # Use the path provided on the command line, or the current directory.
    directory = sys.argv[1] if len(sys.argv) > 1 else "."

    try:
        for name in os.listdir(directory):
            print(name)
    except OSError as error:
        print(f"Could not read directory {directory!r}: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

