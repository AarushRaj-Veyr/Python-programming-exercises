# R28-T005 — Question 50 verification

## Contribution focus

Question 50 defines an `American` class with a static method named `printNationality()`. The method takes no arguments and prints `America`.

## Behaviour verified

The published example calls the method through an instance and directly through the class. Both calls print exactly:

```text
America
America
```

Because the method uses `@staticmethod`, Python does not pass an implicit `self` argument.

## Verification

Run from the repository root:

```bash
python3 work/R28-T005/check.py
```

The checker extracts and executes the actual fenced solution from Question 50. It verifies the exact output, decorator, method signature, runtime descriptor, and both calls. It also rejects deliberately incorrect output.

## Evidence

- `check.py`: extraction and verification tests.
- `extracted.py`: solution extracted from the article.
- `input.txt`: intentionally empty; the example requires no input.
- `expected.txt`: expected output.
- `actual.txt`: output from executing the published example.
- `tool-versions.txt`: Python runtime and platform.
