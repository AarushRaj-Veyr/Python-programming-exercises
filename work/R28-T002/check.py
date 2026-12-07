
from pathlib import Path
import ast
import contextlib
import io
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
    start = re.search(r"(?m)^### Question 37\s*$", article)
    end = re.search(r"(?m)^### Question 38\s*$", article)

    if not start or not end or end.start() <= start.start():
        raise AssertionError("Could not isolate Question 37.")

    section = article[start.start():end.start()]
    blocks = re.findall(
        r"```(?:python|py)?\s*\n(.*?)```", section, re.S | re.I
    )
    matches = [block for block in blocks if "def printList" in block]

    if len(matches) != 1:
        raise AssertionError(
            f"Expected one printList code block; found {len(matches)}."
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


class BoundaryRangeTransformer(ast.NodeTransformer):
    def __init__(self):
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
            node.args[1] = ast.Constant(value=2)
            self.found = True
        return node


def main():
    code = extract_question_code()
    (EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-c", code],
        text=True,
        capture_output=True,
        check=True,
    )

    actual = result.stdout
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")
    (EVIDENCE / "expected.txt").write_text(EXPECTED, encoding="utf-8")

    assert validate_output(actual), "Published output did not match."
    assert result.stderr == "", f"Unexpected stderr: {result.stderr}"

    wrong_output = actual.replace("[1, 4,", "[0, 4,", 1)
    assert wrong_output != actual
    assert not validate_output(wrong_output), "Incorrect output was accepted."

    tree = ast.parse(code)
    transformer = BoundaryRangeTransformer()
    transformed = transformer.visit(tree)

    assert transformer.found, "Could not find range(1, 21)."
    ast.fix_missing_locations(transformed)

    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        exec(compile(transformed, "<article-boundary-test>", "exec"), {})

    boundary_actual = captured.getvalue()
    assert boundary_actual == "[1]\n", (
        f"Boundary test expected '[1]', got {boundary_actual!r}"
    )

    (EVIDENCE / "boundary-actual.txt").write_text(
        boundary_actual, encoding="utf-8"
    )

    print("PASS: Published Question 37 code executed.")
    print("PASS: All 20 expected squares matched.")
    print("PASS: Incorrect output was rejected.")
    print("PASS: Extracted article code passed the range(1, 2) test.")
    print("PASS: Boundary output is [1].")


if __name__ == "__main__":
    main()
