# R28-T007 — Question 16 Verification

## Change made

Corrected the Question 16 description to match its actual solution: selecting odd numbers rather than squaring them.

Preserved the published example and added `0` as the smallest non-negative integer boundary example.

## Derivation

For the published input `1,2,3,4,5,6,7,8,9`:

1. `input()` reads the input as a string.
2. `split(",")` creates nine string elements.
3. The list comprehension converts each element to an integer for the odd-number test.
4. The resulting list is `["1", "3", "5", "7", "9"]`. Its elements remain strings.
5. `join()` combines the elements into `"1,3,5,7,9"`.

For input `0`, the condition is false. The resulting list is empty, and `join()` produces an empty string.

## Verification

Run from the repository root:

```bash
python3 work/R28-T007/check.py
```

The checker extracts the Python code block directly from Question 16 and executes it using the active Python interpreter.

It verifies:

- Published example output.
- Additional boundary example output.
- Intermediate list values and element types.
- Exact printed representation.
- Detection of a deliberately incorrect odd-number condition.
- Subprocess failures and assertion failures.

## Evidence files

- `check.py` — automated verification.
- `extracted.py` — code extracted from the article.
- `inputs.txt` — test inputs.
- `expected.txt` — expected results.
- `actual.txt` — actual results.
- `tool-versions.txt` — Python, OS and Git versions.

## Scope

Only Question 16 in the Python 3 Markdown article and its verification evidence are changed. Question 17 and the legacy Python 2 copy remain untouched.

## Rendering limitation

The repository README does not document a Markdown rendering or regeneration command. The source Markdown and code fences are checked directly; no rendered-site build is claimed.