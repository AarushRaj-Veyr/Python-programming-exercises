from pathlib import Path
import ast
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
EVIDENCE = Path(__file__).resolve().parent

EXPECTED = (
    "[1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, "
    "169, 196, 225, 256, 289, 324, 361, 400]\n"
)


def extract_question_code():
    article = ARTICLE.read_text(encoding="utf-8")

    # Isolate Question 37 so another exercise cannot be selected accidentally.
    start = re.search(r"(?im)^#{1,6}\s*Question\s*37\b.*$", article)
    if not start:
        raise AssertionError("Could not find the Question 37 heading.")

    following = re.search(
        r"(?im)^#{1,6}\s*Question\s*38\b.*$",
        article[start.end():],
    )
    section_end = start.end() + following.start() if following else len(article)
    section = article[start.start():section_end]

    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", section, re.S | re.I)
    matches = [block for block in blocks if "def printList" in block]

    if len(matches) != 1:
        raise AssertionError(
            f"Expected exactly one published printList code block; found {len(matches)}."
        )

    return matches[0]


def validate_output(output):
    if output != EXPECTED:
        return False

    values = ast.literal_eval(output.strip())
    return (
        isinstance(values, list)
        and len(values) == 20
        and values[0] == 1
        and values[-1] == 400
        and values == [number ** 2 for number in range(1, 21)]
    )


def main():
    code = extract_question_code()
    (EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")

    # This example has no input arguments; stdin is intentionally empty.
    result = subprocess.run(
        [sys.executable, "-c", code],
        input="",
        text=True,
        capture_output=True,
        check=True,
    )

    actual = result.stdout
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    (EVIDENCE / "expected.txt").write_text(EXPECTED, encoding="utf-8")

    assert validate_output(actual), "Published example output did not match."
    assert result.stderr == "", f"Unexpected stderr: {result.stderr}"

    # Negative test: a deliberately incorrect first value must be rejected.
    wrong_output = actual.replace("[1, 4,", "[0, 4,", 1)
    assert wrong_output != actual, "Negative test did not alter the output."
    assert not validate_output(wrong_output), (
        "Checker accepted a deliberately incorrect result."
    )

    print("PASS: extracted and executed the published Question 37 example.")
    print("PASS: output contains the 20 expected squares, from 1 to 400.")
    print("PASS: deliberately incorrect output was rejected.")


if __name__ == "__main__":
    main()
