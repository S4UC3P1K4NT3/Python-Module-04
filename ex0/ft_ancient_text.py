import sys


def main() -> None:
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        doc = open(sys.argv[1], "r", encoding="utf-8")
        content = doc.read()
        print("---\n")
        print(f"{content}", end='')
        print("\n---")
        doc.close()
        print(f"File '{sys.argv[1]}' closed.")
    except (FileNotFoundError, PermissionError) as err:
        print(f"Error opening file '{sys.argv[1]}': {err}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        main()
