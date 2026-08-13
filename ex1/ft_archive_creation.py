import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage:  ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO = open(filename, "r")
    except OSError as e:
        print(f"Error opening file '{filename}':  {e}")
        return

    content = file.read()
    print("---")
    print()
    print(content)
    print("---")
    file.close()
    print(f"File '{filename}' closed.")

    lines = content.splitlines()
    new_content = "\n".join(line + "#" for line in lines)

    print()
    print("Transform data:")
    print("---")
    print()
    print(new_content)
    print("---")

    new_filename = input("Enter new file name (or empty): ")

    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    new_file: typing.IO = open(new_filename, "w")
    new_file.write(new_content)
    new_file.close()
    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()