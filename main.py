"""One-line excuse for forgetting a password again.

Writes exactly one line (<=140 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable,
so the entry can be tested locally.
"""
import os

LINE = (
    "Dave in IT reset it after I cried at the login screen during "
    "payroll; he made it 'AskDave' and charges me a coffee per hint."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
