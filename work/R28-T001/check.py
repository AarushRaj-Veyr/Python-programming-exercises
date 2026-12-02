from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"

def validate_output(actual, expected):
    if actual != expected:
        raise AssertionError(
            "Output mismatch.\n"
            f"Expected:\n{expected}\n"
            f"Actual:\n{actual}"
        )

def main():
    article_text = ARTICLE.read_text(encoding="utf-8")
    start = article_text.index("### Question 86")
    end = article_text.index("### Question 87", start)
    section = article_text[start:end]

    match = re.search(
        r"```python[ \t]*\r?\n(.*?)\r?\n```",
        section,
        re.DOTALL
    )
    if not match:
        raise AssertionError("Could not find the published Python example.")

    code = match.group(1).replace("\u00a0", " ")
    (WORK / "extracted.py").write_text(code + "\n", encoding="utf-8")

    expected = (WORK / "expected.txt").read_text(encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-"],
        input=code,
        text=True,
        capture_output=True,
        timeout=10
    )

    if result.returncode != 0:
        raise AssertionError(
            f"Published example failed:\n{result.stderr}"
        )

    actual = result.stdout
    (WORK / "actual.txt").write_text(actual, encoding="utf-8")

    validate_output(actual, expected)

    lines = actual.splitlines()
    if len(lines) != 8:
        raise AssertionError(f"Expected 8 sentences, got {len(lines)}.")

    if lines[0] != "I Play Hockey.":
        raise AssertionError("First combination is incorrect.")

    if lines[-1] != "You Love Football.":
        raise AssertionError("Last combination is incorrect.")

    print("PASS: Actual published example executed.")
    print("PASS: Exact generated output matches.")
    print("PASS: All 8 combinations generated.")
    print("PASS: First intermediate combination verified.")

    deliberately_wrong = actual.replace(
        "I Play Hockey.", "I Play Chess.", 1
    )

    try:
        validate_output(deliberately_wrong, expected)
    except AssertionError:
        print("PASS: Deliberately incorrect output was rejected.")
    else:
        raise AssertionError(
            "Negative test failed: incorrect output was accepted."
        )

if __name__ == "__main__":
    main()
