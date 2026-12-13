from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "100+ Python challenging programming exercises for Python 3.md"
WORK = Path(__file__).resolve().parent

text = ARTICLE.read_text(encoding="utf-8")

section_match = re.search(
    r"### Question 47(.*?)### Question 48",
    text,
    re.DOTALL,
)
assert section_match, "Question 47 section or Question 48 boundary not found."
section = section_match.group(1)

solution_match = re.search(
    r"\*\*Solution:\*\*\s*```python\s*\n(.*?)```",
    section,
    re.DOTALL,
)
assert solution_match, "Published solution code block not found."

solution = solution_match.group(1).strip() + "\n"

expected_solution = (
    "li = [1,2,3,4,5,6,7,8,9,10]\n"
    "evenNumbers = map(lambda x: x**2, filter(lambda x: x%2==0, li))\n"
    "print(evenNumbers)\n"
)
assert solution == expected_solution, "Published solution differs from the original."

(WORK / "extracted.py").write_text(solution, encoding="utf-8")

def run_python(source, filename):
    path = WORK / filename
    path.write_text(source, encoding="utf-8")
    try:
        result = subprocess.run(
            [sys.executable, str(path)],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout
    finally:
        path.unlink(missing_ok=True)

results = []

# 1. Run the exact published solution and verify its map-object output.
published_output = run_python(solution, "published_temp.py")
assert re.fullmatch(
    r"<map object at 0x[0-9a-fA-F]+>\n",
    published_output,
), f"Unexpected published output: {published_output!r}"
results.append("PASS: Published solution prints a map object.")

# 2. Verify the iterator's consumed values using the published source.
consumed_solution = solution.replace(
    "print(evenNumbers)",
    "print(list(evenNumbers))",
    1,
)
consumed_output = run_python(consumed_solution, "consumed_temp.py")
assert consumed_output == "[4, 16, 36, 64, 100]\n"
results.append("PASS: Published iterator produces the expected squares.")

# 3. Verify the smallest meaningful input, [2].
smallest_solution = solution.replace(
    "[1,2,3,4,5,6,7,8,9,10]",
    "[2]",
    1,
).replace(
    "print(evenNumbers)",
    "print(list(evenNumbers))",
    1,
)
smallest_output = run_python(smallest_solution, "smallest_temp.py")
assert smallest_output == "[4]\n"
results.append("PASS: Smallest input [2] produces [4].")

# 4. Extract and run the documented small experiment.
experiment_match = re.search(
    r"\*\*Small experiment:\*\*(.*?)\*\*Solution:\*\*",
    section,
    re.DOTALL,
)
assert experiment_match, "Small experiment section not found."

experiment_code_match = re.search(
    r"```python\s*\n(.*?)```",
    experiment_match.group(1),
    re.DOTALL,
)
assert experiment_code_match, "Experiment code block not found."

experiment_code = experiment_code_match.group(1).strip() + "\n"
experiment_output = run_python(experiment_code, "experiment_temp.py")
assert experiment_output == "map\n[4, 16, 36, 64, 100]\n"
results.append("PASS: Documented experiment output is correct.")

# 5. Create a temporary one-operation mutant and prove the test rejects it.
mutant = solution.replace("x%2==0", "x%2!=0", 1)
assert mutant != solution, "Mutant operation was not applied."

mutant = mutant.replace(
    "print(evenNumbers)",
    "print(list(evenNumbers))",
    1,
)
mutant_output = run_python(mutant, "mutant_temp.py")
assert mutant_output == "[1, 9, 25, 49, 81]\n"
assert mutant_output != consumed_output
results.append("PASS: One-operation mutant is distinguished from the correct solution.")

actual = (
    "Published solution output:\n"
    + published_output
    + "\nConsumed published iterator:\n"
    + consumed_output
    + "\nSmallest input output:\n"
    + smallest_output
    + "\nExperiment output:\n"
    + experiment_output
    + "\nMutant output:\n"
    + mutant_output
    + "\n".join(results)
    + "\n"
)
(WORK / "actual.txt").write_text(actual, encoding="utf-8")

for result in results:
    print(result)

print("All Question 47 checks passed.")
