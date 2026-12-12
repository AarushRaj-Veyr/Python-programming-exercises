
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
WORK = Path(__file__).resolve().parent

source = ARTICLE.read_text(encoding="utf-8")

match = re.search(
    r"### Question 91\b(.*?)### Question 92\b",
    source,
    re.DOTALL,
)
assert match, "Question 91 section was not found."

section = match.group(1)

python_blocks = re.findall(
    r"```python\s*\n(.*?)```", section, re.DOTALL
)
assert len(python_blocks) == 2, (
    f"Expected data and solution Python blocks, found {len(python_blocks)}."
)

text_blocks = re.findall(
    r"```text\s*\n(.*?)```", section, re.DOTALL
)
assert len(text_blocks) == 3, (
    f"Expected three text example blocks, found {len(text_blocks)}."
)

expected_text_blocks = [
    "[24, 35, 70, 155]\n",
    "[10, 20, 30, 40, 50, 60]\n",
    "[20, 30, 40]\n",
]
assert text_blocks == expected_text_blocks, (
    f"Markdown examples differ: {text_blocks!r}"
)

code = python_blocks[-1].strip() + "\n"
EXTRACTED = WORK / "extracted.py"
EXTRACTED.write_text(code, encoding="utf-8")

published = subprocess.run(
    [sys.executable, str(EXTRACTED)],
    text=True,
    capture_output=True,
    check=True,
)
assert published.stderr == ""
assert published.stdout == "[24, 35, 70, 155]\n"
print("PASS: Published example output verified.")

# Smallest list containing indices 0, 4, and 5.
smallest_code = code.replace(
    "[12,24,35,70,88,120,155]",
    "[10,20,30,40,50,60]",
    1,
)
assert smallest_code != code, "Could not prepare smallest example."

smallest_file = WORK / "smallest.py"
smallest_file.write_text(smallest_code, encoding="utf-8")

smallest = subprocess.run(
    [sys.executable, str(smallest_file)],
    text=True,
    capture_output=True,
    check=True,
)
assert smallest.stderr == ""
assert smallest.stdout == "[20, 30, 40]\n"
print("PASS: Smallest supported example output verified.")

# Instrument the actual extracted solution to inspect copy behavior.
instrumented_code = code.replace(
    "li = [x for (i,x) in enumerate(li) if i not in (0,4,5)]",
    "original = li\n"
    "li = [x for (i,x) in enumerate(li) if i not in (0,4,5)]",
    1,
)
instrumented_code = instrumented_code.replace(
    "print(li)",
    "print(original, li, original is li)\n"
    "print(type(li).__name__)\n"
    "print(li)",
    1,
)
assert instrumented_code != code, "Could not instrument solution."

instrumented_file = WORK / "instrumented.py"
instrumented_file.write_text(instrumented_code, encoding="utf-8")

experiment = subprocess.run(
    [sys.executable, str(instrumented_file)],
    text=True,
    capture_output=True,
    check=True,
)

expected_experiment = (
    "[12, 24, 35, 70, 88, 120, 155] "
    "[24, 35, 70, 155] False\n"
    "list\n"
    "[24, 35, 70, 155]\n"
)
assert experiment.stderr == ""
assert experiment.stdout == expected_experiment
print("PASS: Original list preservation and distinct result identity verified.")
print("PASS: Result type verified as list.")

# A deliberately incorrect condition must fail the published example.
wrong_code = code.replace(
    "if i not in (0,4,5)",
    "if i not in (0,4)",
    1,
)
assert wrong_code != code, "Could not create deliberate mutation."

wrong_file = WORK / "deliberately_wrong.py"
wrong_file.write_text(wrong_code, encoding="utf-8")

wrong = subprocess.run(
    [sys.executable, str(wrong_file)],
    text=True,
    capture_output=True,
    check=True,
)
assert wrong.stdout != "[24, 35, 70, 155]\n"
print("PASS: Deliberately incorrect condition was rejected.")

(WORK / "inputs.txt").write_text(
    "This is a fixed-data exercise; no console input is required.\n"
    "Published list: [12,24,35,70,88,120,155]\n"
    "Smallest example list: [10,20,30,40,50,60]\n",
    encoding="utf-8",
)

(WORK / "expected.txt").write_text(
    "Published output: [24, 35, 70, 155]\n"
    "Smallest example output: [20, 30, 40]\n"
    "Original list remains unchanged.\n"
    "Result is a distinct list object of type list.\n"
    "Deliberately incorrect condition must produce a different result.\n",
    encoding="utf-8",
)

(WORK / "actual.txt").write_text(
    "Published stdout: " + repr(published.stdout) + "\n"
    "Smallest stdout: " + repr(smallest.stdout) + "\n"
    "Copy experiment stdout:\n" + experiment.stdout
    + "Wrong mutation stdout: " + repr(wrong.stdout) + "\n",
    encoding="utf-8",
)

instrumented_file.unlink(missing_ok=True)
smallest_file.unlink(missing_ok=True)
wrong_file.unlink(missing_ok=True)

print("All Question 91 checks passed.")
