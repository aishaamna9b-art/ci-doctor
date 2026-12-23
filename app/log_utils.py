import sys


def read_log(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def extract_error_lines(text):
    keywords = ["error", "failed", "exception"]
    result = []
    for line in text.splitlines():
        lower = line.lower()
        if any(word in lower for word in keywords):
            result.append(line)
    return result


def count_errors(lines):
    return len(lines)


def first_error(lines):
    if lines:
        return lines[0]
    return "No error found"


if __name__ == "__main__":
    path = sys.argv[1]
    text = read_log(path)
    errors = extract_error_lines(text)
    print("Errors found:", count_errors(errors))
    print("First error:", first_error(errors))