# R28-T008 — Question 8 Verification

## Contribution

Verified and explained Question 8, which sorts comma-separated words alphabetically.

## Source

`100+ Python challenging programming exercises for Python 3.md`

The checker extracts and executes the actual Python solution from the Question 8 section.

## Test coverage

| Test | Expected result | Status |
|---|---|---|
| Published example | `bag,hello,without,world` | PASS |
| Single word | `hello` | PASS |
| Empty input line | Empty output line | PASS |
| Intermediate state | Sorted list of strings | PASS |
| Deliberate wrong mutation | Descending sort rejected | PASS |

## Technical explanation

- `input()` reads a string.
- `split(',')` produces a list of strings.
- `sort()` modifies the list in place.
- `join()` creates the comma-separated output.
- An empty input line produces `['']`, not an empty list.

## Verification

Run:

```bash
python3 work/R28-T008/check.py
```

All five checks passed.

## Tool versions

- Python 3.14.7
- Git 2.54.0 (Apple Git-157)
- Operating system: macOS

## Evidence files

- `check.py`
- `extracted.py`
- `inputs.txt`
- `expected.txt`
- `actual.txt`
- `tool-versions.txt`
