from pathlib import Path
import ast
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
EVIDENCE = Path(__file__).resolve().parent

EXPECTED = "America\nAmerica\n"


def extract_question_code():
    article = ARTICLE.read_text(encoding="utf-8")

    start = re.search(r"(?m)^### Question 50\s*$", article)
    end = re.search(r"(?m)^### Question 51\s*$", article)

    if not start or not end or end.start() <= start.start():
        raise AssertionError("Could not isolate Question 50.")

    section = article[start.start():end.start()]
    blocks = re.findall(
        r"```(?:python|py)?\s*\n(.*?)```",
        section,
        re.S | re.I,
    )

    matches = [
        block for block in blocks
        if "class American" in block and "printNationality" in block
    ]

    if len(matches) != 1:
        raise AssertionError(
            f"Expected one American solution; found {len(matches)}."
        )

    return matches[0]


def validate_structure(code):
    tree = ast.parse(code)

    classes = [
        node for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "American"
    ]
    assert len(classes) == 1, "Expected exactly one American class."

    methods = [
        node for node in classes[0].body
        if isinstance(node, ast.FunctionDef)
        and node.name == "printNationality"
    ]
    assert len(methods) == 1, "Expected one printNationality method."

    method = methods[0]

    assert any(
        isinstance(decorator, ast.Name)
        and decorator.id == "staticmethod"
        for decorator in method.decorator_list
    ), "printNationality must use @staticmethod."

    args = method.args
    assert not (
        args.posonlyargs
        or args.args
        or args.kwonlyargs
        or args.vararg
        or args.kwarg
    ), "printNationality must take no arguments."

    calls = [
        node.value for node in tree.body
        if isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Call)
    ]

    assert len(calls) == 2, "Expected exactly two demonstration calls."

    first, second = calls

    assert (
        isinstance(first.func, ast.Attribute)
        and first.func.attr == "printNationality"
        and isinstance(first.func.value, ast.Name)
        and first.func.value.id == "anAmerican"
    ), "First call must use the instance."

    assert (
        isinstance(second.func, ast.Attribute)
        and second.func.attr == "printNationality"
        and isinstance(second.func.value, ast.Name)
        and second.func.value.id == "American"
    ), "Second call must use the class."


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


def validate_output(output):
    assert output == EXPECTED, (
        f"Expected {EXPECTED!r}, received {output!r}."
    )


def main():
    EVIDENCE.mkdir(parents=True, exist_ok=True)

    code = extract_question_code()
    validate_structure(code)

    (EVIDENCE / "extracted.py").write_text(code, encoding="utf-8")
    (EVIDENCE / "input.txt").write_text("", encoding="utf-8")

    runtime_code = (
        code
        + '\nassert isinstance(American.__dict__["printNationality"], staticmethod)\n'
    )
    actual = execute(runtime_code)

    (EVIDENCE / "expected.txt").write_text(EXPECTED, encoding="utf-8")
    (EVIDENCE / "actual.txt").write_text(actual, encoding="utf-8")

    validate_output(actual)

    try:
        validate_output(actual.replace("America", "Atlantis", 1))
    except AssertionError:
        pass
    else:
        raise AssertionError("Deliberately incorrect output was accepted.")

    (EVIDENCE / "tool-versions.txt").write_text(
        f"Python: {sys.version}\n"
        f"Platform: {sys.platform}\n",
        encoding="utf-8",
    )

    print("PASS: Published Question 50 code extracted and executed.")
    print("PASS: Exact output matched: America, America.")
    print("PASS: @staticmethod decorator verified.")
    print("PASS: Method takes no arguments.")
    print("PASS: Instance and class calls verified.")
    print("PASS: Runtime staticmethod descriptor verified.")
    print("PASS: Deliberately incorrect output was rejected.")


if __name__ == "__main__":
    main()
