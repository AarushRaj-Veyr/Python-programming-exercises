# R28-T009 — Question 91 Verification

## Contribution

Explains the list-comprehension solution in Question 91, which removes elements at indices `0`, `4`, and `5`.

## Source

`100+ Python challenging programming exercises for Python 3.md`

The checker extracts and executes the actual published solution from Question 91.

## Behavior explained

- `enumerate(li)` produces index-value pairs.
- The list comprehension traverses the input once and creates a new list.
- The original list object remains unchanged.
- Reassigning `li` makes it refer to the new list.
- Time complexity: **O(n)**.
- Auxiliary space complexity: **O(n)**.

## Verification

Run from the repository root:

```bash
python3 work/R28-T009/check.py
```

The checker verifies:

1. Published example output.
2. Smallest supported six-element example.
3. Preservation of the original list.
4. Distinct result identity and `list` type.
5. Rejection of a deliberately incorrect condition.

## Evidence files

- `check.py` — automated checks using the extracted article solution.
- `extracted.py` — extracted published solution.
- `inputs.txt` — test input documentation.
- `expected.txt` — expected behavior and outputs.
- `actual.txt` — captured execution results.
- `tool-versions.txt` — environment and tool versions.