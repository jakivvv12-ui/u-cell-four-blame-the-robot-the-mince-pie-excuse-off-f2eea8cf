import os

LINE = (
    "Santa had already been, so the pie was unclaimed property. "
    "I am the property department."
)


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
