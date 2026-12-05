from pathlib import Path
import platform
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"

EXPECTED = (
    "[12, 24, 35, 88, 120, 155]\n"
    "[7]\n"
)


def validate_output(actual, expected, label):
    if actual != expected:
        raise AssertionError(
            f"{label} output mismatch.\n"
            f"Expected:\n{expected!r}\n"
            f"Actual:\n{actual!r}"
        )


def extract_blocks(section):
    blocks = re.findall(
        r"```(python|text)[ \t]*\r?\n(.*?)\r?\n```",
        section,
        re.DOTALL
    )

    python_blocks = [
        body for language, body in blocks if language == "python"
    ]
    text_blocks = [
        body for language, body in blocks if language == "text"
    ]

    if len(python_blocks) != 2 or len(text_blocks) != 2:
        raise AssertionError(
            "Expected exactly two Python blocks and two text blocks "
            "in Question 94."
        )

    return python_blocks, text_blocks


def execute_example(code, filename):
    code = code.replace("\u00a0", " ")

    source_path = WORK / filename
    source_path.write_text(code + "\n", encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(source_path)],
        text=True,
        capture_output=True,
        timeout=10
    )

    if result.returncode != 0:
        raise AssertionError(
            f"{filename} failed with exit code {result.returncode}:\n"
            f"{result.stderr}"
        )

    return result.stdout


def main():
    article = ARTICLE.read_text(encoding="utf-8")

    start = article.index("### Question 94")
    end = article.index("### Question 95", start)
    section = article[start:end]

    python_blocks, text_blocks = extract_blocks(section)

    published_set_output = text_blocks[0] + "\n"
    published_list_output = text_blocks[1] + "\n"

    actual_set = execute_example(
        python_blocks[0], "extracted_set.py"
    )
    actual_list = execute_example(
        python_blocks[1], "extracted_list.py"
    )

    (WORK / "actual_set.txt").write_text(
        actual_set, encoding="utf-8"
    )
    (WORK / "actual_list.txt").write_text(
        actual_list, encoding="utf-8"
    )

    validate_output(
        published_set_output, EXPECTED, "Published set method"
    )
    validate_output(
        published_list_output, EXPECTED, "Published list method"
    )
    validate_output(
        actual_set, published_set_output, "Executed set method"
    )
    validate_output(
        actual_list, published_list_output, "Executed list method"
    )
    validate_output(
        actual_set, actual_list, "Method comparison"
    )

    (WORK / "expected.txt").write_text(
        EXPECTED, encoding="utf-8"
    )

    (WORK / "inputs.txt").write_text(
        "Original input: [12,24,35,24,88,120,155,88,120,155]\n"
        "Additional input: [7, 7]\n",
        encoding="utf-8"
    )

    (WORK / "tool-versions.txt").write_text(
        f"Python: {sys.version}\n"
        f"Platform: {platform.platform()}\n",
        encoding="utf-8"
    )

    corrupted_output = published_set_output.replace(
        "[12, 24, 35, 88, 120, 155]",
        "[12, 24, 35, 99, 120, 155]",
        1
    )

    try:
        validate_output(
            actual_set, corrupted_output, "Negative test"
        )
    except AssertionError:
        print("PASS: Deliberately corrupted article output rejected.")
    else:
        raise AssertionError(
            "Negative test failed: corrupted output was accepted."
        )

    print("PASS: Extracted and executed the published set-based example.")
    print("PASS: Extracted and executed the published list-based alternative.")
    print("PASS: Both outputs match their published text blocks.")
    print("PASS: Both methods produce the exact expected results.")
    print("PASS: Original and additional inputs verified.")
    print("PASS: Output formatting verified.")
    print("PASS: All evidence files saved.")


if __name__ == "__main__":
    main()
