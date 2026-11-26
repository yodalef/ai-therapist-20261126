LINE = "Your diagnosis: chronic overthinking, with a side of refreshing the page to see if anyone replied. That'll be $200. Same time next week?"


def validated_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"the diagnosis must be 1-200 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
