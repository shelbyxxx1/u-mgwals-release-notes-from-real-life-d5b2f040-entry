import os


ENTRY = 'v1.2.0 — Flossing upgraded from "daily" to "the night before the dentist". Compliance: 100% (one night a year).'

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "wb") as entry_file:
        entry_file.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
