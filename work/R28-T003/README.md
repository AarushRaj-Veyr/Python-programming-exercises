# R28-T003 — Question 94 Verification

## Objective
Verify the duplicate-removal exercise in Question 94 and compare the published set-based implementation with a list-based alternative.

## Implementations
1. Published implementation: uses a set to track previously encountered values.
2. Alternative implementation: uses a list to track accepted values.

Both preserve the original order of first occurrences.

## Test inputs
- Original: [12, 24, 35, 24, 88, 120, 155, 88, 120, 155]
- Additional: [7, 7]

## Expected output
[12, 24, 35, 88, 120, 155]
[7]

## Complexity
- Set-based implementation: O(n) average time.
- List-based implementation: O(n²) worst-case time.
- Both: O(n) additional space.

## Verification
Run from the repository root:

    python3 work/R28-T003/check.py

The checker extracts both Python examples from the Markdown article, executes them, compares their output with the published text blocks, checks expected results and verifies that deliberately corrupted output is rejected.

## Evidence files
- check.py — verification script
- extracted_set.py — extracted published implementation
- extracted_list.py — extracted alternative
- actual_set.txt — actual published implementation output
- actual_list.txt — actual alternative output
- expected.txt — expected output
- inputs.txt — test inputs
- tool-versions.txt — environment information

## Rendering verification
The repository README does not document a separate Markdown build or rendering process. The edited Markdown section was inspected directly. GitHub Markdown rendering should be reviewed in the pull request before requesting review.
