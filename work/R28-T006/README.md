# R28-T006 — Question 28 Verification

## Change made
Refactored Question 28 to store the result of `str(n)` in `value_as_text` before printing it.

## Examples
- Published example: `printValue(3)`
- Additional example: `printValue(0)`, the smallest non-negative integer.

## Intermediate values
| Call | Input type | Converted value | Converted type |
|---|---|---|---|
| `printValue(3)` | `int` | `"3"` | `str` |
| `printValue(0)` | `int` | `"0"` | `str` |

## Expected output
```text
3
0
```

## Verification
Run from the repository root:

```bash
python3 work/R28-T006/check.py
```

The checker extracts the Python code block from Question 28 in the Markdown article, saves it as `extracted.py`, and executes that extracted code using the active Python interpreter.

It verifies:
- The Question 28 section and its single Python code block exist.
- The conversion uses `str(n)` and stores the result in `value_as_text`.
- Both example calls are present.
- The exact console output matches `expected.txt`.
- The printed intermediate values are strings.

Subprocess failures and failed assertions cause the checker to exit unsuccessfully.

## Evidence files
- `check.py` — automated verification.
- `extracted.py` — code extracted from the article.
- `inputs.txt` — function arguments used in the examples.
- `expected.txt` — expected console output.
- `actual.txt` — actual console output from the checker.
- `tool-versions.txt` — Python, OS, and Git versions.

## Scope
Only Question 28 in the Python 3 Markdown article is changed. Question 29 and the legacy Python 2 `.txt` copy are not modified.

## Rendering limitation
The repository README does not document a page-rendering or regeneration command. Markdown source structure and code fences are checked directly; no rendered-site build is claimed.