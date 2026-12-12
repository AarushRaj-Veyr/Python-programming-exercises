
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
WORK = Path(__file__).resolve().parent
EXTRACTED = WORK / "extracted.py"

source = ARTICLE.read_text(encoding="utf-8")

match = re.search(
    r"### Question 8\b(.*?)### Question 9\b",
    source,
    re.DOTALL,
)
assert match, "Question 8 section was not found."

section = match.group(1)

blocks = re.findall(r"```python\s*\n(.*?)```", section, re.DOTALL)
assert len(blocks) == 1, (
    f"Expected exactly one Python solution block, found {len(blocks)}."
)

code = blocks[0].strip() + "\n"
EXTRACTED.write_text(code, encoding="utf-8")

tests = [
    {
        "name": "Published example",
        "input": "without,hello,bag,world\n",
        "expected": "bag,hello,without,world\n",
        "expected_items": ["bag", "hello", "without", "world"],
    },
    {
        "name": "Single-word input",
        "input": "hello\n",
        "expected": "hello\n",
        "expected_items": ["hello"],
    },
    {
        "name": "Empty input line",
        "input": "\n",
        "expected": "\n",
        "expected_items": [""],
    },
]

actual_results = []

for test in tests:
    result = subprocess.run(
        [sys.executable, str(EXTRACTED)],
        input=test["input"],
        text=True,
        capture_output=True,
        check=True,
    )

    assert result.stderr == "", (
        f"{test['name']}: unexpected stderr: {result.stderr!r}"
    )
    assert result.stdout == test["expected"], (
        f"{test['name']}: expected {test['expected']!r}, "
        f"got {result.stdout!r}"
    )

    actual_results.append(
        f"{test['name']}\n"
        f"Input: {test['input']!r}\n"
        f"Expected stdout: {test['expected']!r}\n"
        f"Actual stdout: {result.stdout!r}\n"
    )

    print(f"PASS: {test['name']} output verified.")

# Verify the intermediate list and its type using the actual extracted code.
instrumented = code.replace(
    "print(','.join(items))",
    "print(repr(items), type(items).__name__)\n"
    "print(','.join(items))",
)
assert instrumented != code, "Could not instrument the extracted solution."

instrumented_file = WORK / "instrumented.py"
instrumented_file.write_text(instrumented, encoding="utf-8")

result = subprocess.run(
    [sys.executable, str(instrumented_file)],
    input="without,hello,bag,world\n",
    text=True,
    capture_output=True,
    check=True,
)

expected_instrumented = (
    "['bag', 'hello', 'without', 'world'] list\n"
    "bag,hello,without,world\n"
)
assert result.stdout == expected_instrumented, (
    f"Intermediate list/type mismatch: {result.stdout!r}"
)
print("PASS: Sorted intermediate list and list type verified.")

# A deliberately incorrect descending sort must fail the published example.
wrong_code = code.replace(
    "items.sort()",
    "items.sort(reverse=True)",
)
assert wrong_code != code, "Could not create the deliberate mutation."

wrong_file = WORK / "deliberately_wrong.py"
wrong_file.write_text(wrong_code, encoding="utf-8")

wrong_result = subprocess.run(
    [sys.executable, str(wrong_file)],
    input="without,hello,bag,world\n",
    text=True,
    capture_output=True,
    check=True,
)
assert wrong_result.stdout != "bag,hello,without,world\n", (
    "The deliberately incorrect version unexpectedly passed."
)
print("PASS: Deliberately incorrect descending sort was rejected.")

(WORK / "actual.txt").write_text(
    "\n".join(actual_results), encoding="utf-8"
)

instrumented_file.unlink(missing_ok=True)
wrong_file.unlink(missing_ok=True)

print("All Question 8 checks passed.")
