import os

ENTRY = (
    "Grandma, I'm a cloud engineer: I keep the company's photos in a "
    "rented attic, and when its roof leaks at 3 a.m., they call me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
