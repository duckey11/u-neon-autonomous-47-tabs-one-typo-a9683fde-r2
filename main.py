import os


def main():
    line = (
        "I opened 47 tabs and put the typo to a vote: 23 tabs voted to fix it, "
        "23 voted to keep it, and the last tab abstained, "
        "so the typo stays by one abstention."
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created and os.path.abspath(out_dir) != "/output":
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
