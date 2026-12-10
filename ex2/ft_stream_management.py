import sys


def main() -> None:
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        doc = open(sys.argv[1], "r", encoding="utf-8")
        content = doc.read()
        print("---\n")
        print(f"{content}", end="")
        print("\n---")
        doc.close()
        print(f"File '{sys.argv[1]}' closed.\n")
        print("Transform data:")
        print("---")
        newcontent = ""
        for elem in content:
            if elem == "\n":
                newcontent += "#\n"
            else:
                newcontent += elem
        print(newcontent)
        print("---")
        print("Enter new file name (or empty): ", end="", flush=True)
        namefile = str(sys.stdin.readline().strip("\n"))
        if len(namefile) == 0:
            print("Not saving data.", flush=True)
            return
        filesave = open(namefile, "x")
        filesave.write(newcontent)
        print(f"data saved in {namefile}", flush=True)

    except (FileNotFoundError, PermissionError, TypeError) as err:
        print(f"Error opening file '{sys.argv[1]}': {err}")
    except FileExistsError:
        doc = open(namefile, "w")
        doc.write(newcontent)
        print(f"data saved in {namefile}", flush=True)


if __name__ == "__main__":
    print("=== Cyber Archives Recovery & Preservation ===")
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        main()
