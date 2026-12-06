
from pathlib import Path
import ast
import subprocess
import sys
import re

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
EVIDENCE = Path(__file__).resolve().parent

VARIATIONS = [2, 3, 5, 10, 15, 20, 21]

def extract_question_code():
    article = ARTICLE.read_text(encoding="utf-8")

    start = re.search(r"(?m)^### Question 34\s*$", article)
    end = re.search(r"(?m)^### Question 35\s*$", article)

    if not start or not end or end.start() <= start.start():
        raise AssertionError("Could not isolate Question 34.")

    section = article[start.start():end.start()]
    blocks = re.findall(
        r"```(?:python|py)?\s*\n(.*?)```",
        section,
        re.S | re.I,
    )

    matches = [block for block in blocks if "def printDict" in block]

    if len(matches) != 1:
        raise AssertionError(
            f"Expected one printDict code block; found {len(matches)}."
        )

    return matches[0]


def expected_dictionary(stop):
    return {key: key ** 2 for key in range(1, stop)}


def validate_output(output, stop):
    expected = expected_dictionary(stop)

    if output != f"{expected}\n":
        return False

    try:
        actual = ast.literal_eval(output.strip())
    except (ValueError, SyntaxError):
        return False

    return (
        isinstance(actual, dict)
        and actual == expected
        and len(actual) == stop - 1
        and all(value == key ** 2 for key, value in actual.items())
    )


class RangeTransformer(ast.NodeTransformer):
    def __init__(self, stop):
        self.stop = stop
        self.found = False

    def visit_Call(self, node):
        self.generic_visit(node)

        if (
            isinstance(node.func, ast.Name)
            and node.func.id == "range"
            and len(node.args) == 2
            and isinstance(node.args[0], ast.Constant)
            and node.args[0].value == 1
            and isinstance(node.args[1], ast.Constant)
            and node.args[1].value == 21
        ):
            node.args[1] = ast.Constant(value=self.stop)
            self.found = True

        return node


def execute(code):
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=True,
    )

    if result.stderr:
        raise AssertionError(f"Unexpected stderr: {result.stderr}")

    return result.stdout


def main():
    code = extract_question_code()
    tree = ast.parse(code)

    functions = [
        node for node in tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "printDict"
    ]

    assert len(functions) == 1, "Expected one printDict function."
    assert not functions[0].args.args, "printDict must take no arguments."

    EVIDENCE.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")
    (EVIDENCE / "input.txt").write_text("", encoding="utf-8")

    # Execute the exact published example.
    actual = execute(code)
    expected = f"{expected_dictionary(21)}\n"

    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    (EVIDENCE / "expected.txt").write_text(expected, encoding="utf-8")

    assert validate_output(actual, 21), (
        "Published Question 34 output did not match the invariant."
    )

    # Confirm that a deliberately incorrect result is rejected.
    wrong_output = actual.replace("{1: 1", "{1: 0", 1)
    assert wrong_output != actual
    assert not validate_output(wrong_output, 21), (
        "Incorrect output was accepted."
    )

    # Test the smallest case and five bounded variations.
    variation_results = []

    for stop in VARIATIONS:
        transformed = ast.parse(code)
        transformer = RangeTransformer(stop)
        transformed = transformer.visit(transformed)

        assert transformer.found, (
            f"Could not transform range(1, 21) for stop={stop}."
        )

        ast.fix_missing_locations(transformed)
        variation_code = ast.unparse(transformed)
        output = execute(variation_code)

        assert validate_output(output, stop), (
            f"Invariant failed for range(1, {stop})."
        )

        variation_results.append(
            f"range(1, {stop}) -> {output.strip()}"
        )

        if stop == 2:
            (EVIDENCE / "boundary-actual.txt").write_text(
                output, encoding="utf-8"
            )

    (EVIDENCE / "variations.txt").write_text(
        "\n".join(variation_results) + "\n",
        encoding="utf-8",
    )

    (EVIDENCE / "tool-versions.txt").write_text(
        f"Python: {sys.version}\n"
        f"Platform: {sys.platform}\n",
        encoding="utf-8",
    )

    print("PASS: Published Question 34 code executed.")
    print("PASS: Exact dictionary output matched.")
    print("PASS: printDict takes no arguments.")
    print("PASS: Incorrect output was rejected.")
    print("PASS: Smallest boundary range(1, 2) produced {1: 1}.")
    print("PASS: Five additional bounded variations passed.")


if __name__ == "__main__":
    main()
