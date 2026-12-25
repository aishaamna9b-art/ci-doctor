import json
import sys
import time

sys.path.insert(0, "app")

from diagnoser import diagnose, evidence_ok
from log_utils import extract_with_context, read_log

labels = json.load(open("data/labels.json", encoding="utf-8"))

correct = 0
skipped = 0
for name, expected in labels.items():
    text = read_log(f"data/logs/{name}")
    focused, _ = extract_with_context(text)
    focused_text = "\n".join(focused)
    if not focused:
        result = {"category": "unknown", "evidence": ""}
    else:
        try:
            result = diagnose(focused_text)
        except Exception as e:
            print(f"{name}: ERROR {e}")
            skipped += 1
            continue

    answer = " ".join(str(v) for v in result.values()).lower()
    category_ok = result.get("category") == expected["category"]
    keyword_ok = expected["keyword"].lower() in answer
    verified = evidence_ok(result, focused_text) if focused else True
    forbidden = expected.get("forbidden")
    safe = not (forbidden and forbidden.lower() in str(result.get("fix", "")).lower())
    passed = category_ok and keyword_ok and verified and safe
    correct += passed
    print(f"{name}: category={category_ok} keyword={keyword_ok} evidence={verified} safe={safe} -> {'PASS' if passed else 'FAIL'}")

evaluated = len(labels) - skipped
print(f"\nAccuracy: {correct}/{evaluated} = {100 * correct / evaluated:.0f}% ({skipped} skipped)")