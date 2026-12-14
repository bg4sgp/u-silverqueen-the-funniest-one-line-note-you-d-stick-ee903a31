import os

NOTE = (
    "Morning, love. You're doing better than you think. "
    "Also: I used your toothpaste, stole your hoodie, and made coffee. Forgive me?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
