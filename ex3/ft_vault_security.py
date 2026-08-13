def secure_archive(filename, action="read", content=None):
    if action in (0, "read"):
        try:
            with open(filename, "r") as file:
                data = file.read()
            return (True, data)
        except OSError as e:
            return (False, str(e))

    elif action in (1, "write"):
        try:
            with open(filename, "w") as file:
                file.write(content)
            return (True, "Content successfully written to file")
        except OSError as e:
            return (False, str(e))

    return (False, "Invalid action")


def main() -> None:
    print("=== Cyber Archives Security ===")

    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print()
    print("Using 'secure_archive' to read from a regular file:")
    result, content = secure_archive("ancient_fragment.txt")
    print((result, content))

    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_fragment.txt", "write", content))


if __name__ == "__main__":
    main()