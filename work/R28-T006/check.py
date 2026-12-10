from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
EVIDENCE = Path(__file__).resolve().parent

source = ARTICLE.read_text(encoding="utf-8")

match = re.search(
    r"(?ms)^### Question 28\s+(.*?)(?=^### Question 29\s)",
    source,
)
assert match, "Question 28 section not found."

section = match.group(1)

assert "### Question 28" not in section
assert "### Question 29" not in section

blocks = re.findall(r"```python\s*\n(.*?)```", section, re.S)
assert len(blocks) == 1, f"Expected one Python code block, found {len(blocks)}."

code = blocks[0]
(EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")

# Confirm the example calls and conversion are in the extracted article code.
assert re.search(r"value_as_text\s*=\s*str\(n\)", code)
assert re.search(r"printValue\(3\)", code)
assert re.search(r"printValue\(0\)", code)

# Execute the exact extracted code in a subprocess.
result = subprocess.run(
    [sys.executable, str(EVIDENCE / "extracted.py")],
    input="",
    text=True,
    capture_output=True,
    check=True,
)

expected = (EVIDENCE / "expected.txt").read_text(encoding="utf-8")
assert result.stdout == expected, (
    f"Output mismatch. Expected {expected!r}, got {result.stdout!r}"
)
assert result.stderr == "", f"Unexpected stderr: {result.stderr!r}"

(EVIDENCE / "actual.txt").write_text(result.stdout, encoding="utf-8")

# Instrument the extracted code's print function to inspect actual values.
captured = []

def capture_print(value):
    captured.append((value, type(value)))

namespace = {"print": capture_print}
exec(compile(code, str(ARTICLE), "exec"), namespace)

assert captured == [("3", str), ("0", str)], (
    f"Intermediate values/types incorrect: {captured!r}"
)

print("PASS: Question 28 extracted code executes correctly.")
print("PASS: Intermediate values are strings: '3' and '0'.")
print("PASS: Exact output formatting verified.")