import re
import sys


def read_log(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def clean_line(line):
    # Line aarambathula irukkura timestamp-ah remove pannum
    return re.sub(r"^\d{4}-\d{2}-\d{2}T[\d:.]+Z ?", "", line)


def extract_with_context(text, before=3, after=2):
    lines = [clean_line(l) for l in text.splitlines()]
    keywords = ["error", "failed", "exception"]
    keep = set()
    for i, line in enumerate(lines):
        if any(word in line.lower() for word in keywords):
            start = max(0, i - before)
            end = min(len(lines), i + after + 1)
            keep.update(range(start, end))
    return [lines[j] for j in sorted(keep)], len(lines)


if __name__ == "__main__":
    path = sys.argv[1]
    text = read_log(path)
    focused, total = extract_with_context(text)
    print("Lines kept:", len(focused), "of", total)
    print("-----")
    print("\n".join(focused))