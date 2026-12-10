
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
EVIDENCE = Path(__file__).resolve().parent

source = ARTICLE.read_text(encoding="utf-8")

match = re.search(
    r"(?ms)^### Question 16\s+(.*?)(?=^### Question 17\s)",
    source,
)
assert match, "Question 16 section not found."

section = match.group(1)

blocks = re.findall(r"```python\s*\n(.*?)```", section, re.S)
assert len(blocks) == 1, f"Expected one Python code block, found {len(blocks)}."

code = blocks[0]
(EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")

assert "values = input()" in code
assert 'values.split(",")' in code
assert 'int(x)%2!=0' in code
assert 'print(",".join(numbers))' in code

# Published example and additional boundary example.
fixtures = [
    ("1,2,3,4,5,6,7,8,9\n", "1,3,5,7,9\n",
     ["1", "3", "5", "7", "9"]),
    ("0\n", "\n", []),
]

actual_results = []

for input_data, expected_output, expected_values in fixtures:
    result = subprocess.run(
        [sys.executable, str(EVIDENCE / "extracted.py")],
        input=input_data,
        text=True,
        capture_output=True,
        check=True,
    )

    assert result.stdout == expected_output, (
        f"Output mismatch for {input_data!r}: "
        f"expected {expected_output!r}, got {result.stdout!r}"
    )
    assert result.stderr == "", f"Unexpected stderr: {result.stderr!r}"

    actual_results.append(result.stdout)

    # Execute the same extracted code with instrumented input/print
    # to verify the intermediate list value and its string elements.
    captured = []
    namespace = {
        "input": lambda: input_data.rstrip("\n"),
        "print": lambda value: captured.append(value),
    }
    exec(compile(code, str(ARTICLE), "exec"), namespace)

    assert namespace["numbers"] == expected_values
    assert all(isinstance(value, str) for value in namespace["numbers"])
    assert captured == [expected_output.rstrip("\n")]

# Confirm that a deliberately incorrect condition is detected.
wrong_code = code.replace("int(x)%2!=0", "int(x)%2==0", 1)
assert wrong_code != code, "Could not create the deliberate wrong-result test."

wrong_result = subprocess.run(
    [sys.executable, "-c", wrong_code],
    input="1,2,3,4,5,6,7,8,9\n",
    text=True,
    capture_output=True,
    check=True,
)

assert wrong_result.stdout != fixtures[0][1], (
    "The deliberate wrong result was not detected."
)

expected_file = (
    "Published input:\n1,2,3,4,5,6,7,8,9\n"
    "Expected stdout: '1,3,5,7,9\\n'\n\n"
    "Additional input:\n0\n"
    "Expected stdout: '\\n'\n"
)
(EVIDENCE / "expected.txt").write_text(expected_file, encoding="utf-8")

actual_file = (
    f"Published stdout: {actual_results[0]!r}\n"
    f"Additional stdout: {actual_results[1]!r}\n"
)
(EVIDENCE / "actual.txt").write_text(actual_file, encoding="utf-8")

print("PASS: Published example output verified.")
print("PASS: Additional input 0 produces an empty line.")
print("PASS: Intermediate list values and string types verified.")
print("PASS: Exact output formatting verified.")
print("PASS: Deliberately incorrect condition produces a different result.")
