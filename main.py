import os

TEXT = (
    "3:00 PM. Marcus offered to refill me at 2:40 and you said "
    "'I'm good.' Marcus microwaves fish in the shared kitchen. "
    "Even he could tell I wasn't."
)


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry text must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
