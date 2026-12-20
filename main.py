import os

LINE = "Yesterday you said 'tomorrow,' and today IS tomorrow, so two stories tonight, that's the deal."


def output_path():
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if entry_out.endswith(".txt"):
            return entry_out
        return os.path.join(entry_out, "entry.txt")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
