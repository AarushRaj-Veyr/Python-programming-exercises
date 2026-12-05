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


def extract_block(section, language):
    match = re.search(
        rf"```{re.escape(language)}[ \t]*\r?\n(.*?)\r?\n```",
        section,
        re.DOTALL
    )

    if not match:
        raise AssertionError(
            f"Could not find the published {language} block."
        )

    return match.group(1) + "\n"


def main():
    article_text = ARTICLE.read_text(encoding="utf-8")

    start = article_text.index("### Question 86")
    end = article_text.index("### Question 87", start)
    section = article_text[start:end]

    code = extract_block(section, "python").replace("\u00a0", " ")
    published_output = extract_block(section, "text")

    (WORK / "extracted.py").write_text(
        code, encoding="utf-8"
    )

    expected = (WORK / "expected.txt").read_text(
        encoding="utf-8"
    )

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

    (WORK / "actual.txt").write_text(
        actual, encoding="utf-8"
    )

    # Compare executed code with the output published in the article.
    validate_output(actual, published_output)

    # Also verify that the saved evidence matches the article.
    validate_output(published_output, expected)

    lines = actual.splitlines()

    if len(lines) != 8:
        raise AssertionError(f"Expected 8 sentences, got {len(lines)}.")

    if lines[0] != "I Play Hockey.":
        raise AssertionError("First combination is incorrect.")

    if lines[-1] != "You Love Football.":
        raise AssertionError("Last combination is incorrect.")

    print("PASS: Actual published example executed.")
    print("PASS: Executed output matches the article's text block.")
    print("PASS: Article output matches expected.txt.")
    print("PASS: All 8 combinations generated.")
    print("PASS: First and last combinations verified.")

    # Negative test: corrupt a copy of the article's output block.
    corrupted_section = section.replace(
        "I Play Hockey.", "I Play Chess.", 1
    )
    corrupted_output = extract_block(corrupted_section, "text")

    try:
        validate_output(actual, corrupted_output)
    except AssertionError:
        print("PASS: Corrupted article output was rejected.")
    else:
        raise AssertionError(
            "Negative test failed: corrupted article output was accepted."
        )


if __name__ == "__main__":
    main()
