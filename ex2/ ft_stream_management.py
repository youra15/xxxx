import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage:  ft_stream_management.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file: typing.IO = open(filename, "r")
    except OSError as e:
        print(f"[STDERR] Error opening file '{filename}':  {e}", file=sys.stderr)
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

    sys.stdout.write("Enter new file name (or empty):  ")
    sys.stdout.flush()
    new_filename = sys.stdin.readline().rstrip("\n")

    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")

    try:
        new_file: typing.IO = open(new_filename, "w")
        new_file.write(new_content)
        new_file.close()
    except OSError as e:
        print(f"[STDERR] Error opening file '{new_filename}':  {e}", file=sys.stderr)
        print("Data not saved.")
        return

    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()