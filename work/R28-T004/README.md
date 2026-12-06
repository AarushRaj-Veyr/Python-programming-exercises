# R28-T004 — Question 34 verification

## Contribution focus

Question 34 defines `printDict()` without arguments. It builds a dictionary with integer keys 1 through 20 and each key's square as its value.

## Invariant

The result must be a dictionary containing exactly the keys 1 through 20. For every key `k`, its value must equal `k ** 2`. The printed representation must match Python's dictionary formatting exactly.

The smallest one-iteration range is `range(1, 2)`. Since the stop value is excluded, it produces `{1: 1}`. The function remains a no-input function; the test changes the loop bound in the extracted code rather than adding function arguments.

## Verification

Run from the repository root:

```bash
python3 work/R28-T004/check.py
```

The checker extracts the actual fenced `printDict()` solution from Question 34, executes it with Python, checks the exact output and invariant, and rejects a deliberately corrupted result.

It also tests these range bounds:

- `range(1, 2)` — smallest boundary case
- `range(1, 3)`
- `range(1, 5)`
- `range(1, 10)`
- `range(1, 15)`
- `range(1, 20)`
- `range(1, 21)` — published example

## Evidence

- `check.py`: extraction and verification tests.
- `extracted.py`: solution code extracted from the article.
- `input.txt`: intentionally empty because `printDict()` takes no arguments.
- `expected.txt`: expected output for the published example.
- `actual.txt`: actual output from executing the published example.
- `boundary-actual.txt`: output for the smallest range case.
- `variations.txt`: outputs for all bounded range variations.
- `tool-versions.txt`: Python runtime and platform.