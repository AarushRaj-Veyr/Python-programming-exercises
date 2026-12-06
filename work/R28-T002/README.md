# R28-T002 — Question 37 verification

## Contribution focus
Question 37 defines `printList()` without parameters. It creates a list of
squares for integers from 1 through 20 and prints the list.

## Boundary and precondition
The loop uses `range(1, 21)`. Its start value is 1 and its exclusive stop
value is 21. The first iteration has `i = 1`, so the intermediate calculation
is `1 ** 2 = 1`. The final iteration has `i = 20`, producing `400`.

This is a no-input demonstration: the function accepts no arguments. The
smallest generated value is used as the boundary case; no input parameter
or universal invalid-input rule is invented.

## Verification
Run from the repository root:

    python3 work/R28-T002/check.py

The checker extracts the actual fenced `printList` example from the Question
37 section of the article, executes it with Python, checks the exact printed
output and verifies that a deliberately corrupted result is rejected.

The checker also tests the smallest range case by transforming the
extracted range(1, 21) into range(1, 2). It verifies that the output
is [1].

## Evidence
- `extracted.py`: code extracted from the article.
- `expected.txt`: expected printed output.
- `actual.txt`: captured output from the published example.
- `input.txt`: intentionally empty because the function takes no input.
- `tool-versions.txt`: runtime and platform information.
- boundary-actual.txt: captured output from the smallest range test.