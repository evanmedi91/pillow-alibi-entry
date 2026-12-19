# Writes the pillow's one-line alibi to entry.txt.
# The pillow pleads its case in one sentence under 160 characters.
import os

ENTRY = (
    "In my defense, you hit snooze four times and called every one of "
    "them 'five more minutes with my best friend.'"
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
