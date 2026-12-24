import json
import sys
import time

sys.path.insert(0, "app")

from diagnoser import diagnose, evidence_ok
from log_utils import extract_with_context, read_log

labels = json.load(open("data/labels.json", encoding="utf-8"))

correct = 0
for name, expected in labels.items():
    text = read_log(f"data/logs/{name}")
    focused, _ = extract_with_context(text)
    focused_text = "\n".join(focused)
    try:
        result = diagnose(focused_text)
    except Exception as e:
        print(f"{name}: ERROR {e}")
        continue

    category_ok = result.get("category") == expected["category"]
    answer = " ".join(str(v) for v in result.values()).lower()
    keyword_ok = expected["keyword"].lower() in answer
    verified = evidence_ok(result, focused_text)
    passed = category_ok and keyword_ok and verified
    correct += passed
    print(f"{name}: category={category_ok} keyword={keyword_ok} evidence={verified} -> {'PASS' if passed else 'FAIL'}")
    time.sleep(2)

print(f"\nAccuracy: {correct}/{len(labels)} = {100 * correct / len(labels):.0f}%")