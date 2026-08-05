# Verification Record

Verification was performed without modifying the source files.

## Environment

```text
Python 3.13.5
```

## Syntax check

Each original script successfully passed:

```bash
python3 -m py_compile <source-file>
```

## Smoke-test coverage

### Version 1

Test input:

```text
100
expense
lunch 20
```

Observed final calculation:

```text
Your new balanceis 80.000000
```

The original validation message `invalid input` also appeared and is documented as an existing limitation.

### Version 2

A clean-directory run used:

```text
initial balance: 100
add: lunch -20
view
exit
```

The displayed balance was `80.00`, and the generated file contained:

```text
100.0
lunch,-20.0
```

### Version 3

A clean-directory run added:

```text
meal lunch -20, salary stipend 50
```

The program displayed a total balance of `130.00`, printed the nested category tree, and returned the `meal` transaction when filtering by the parent category `expense`. It saved:

```text
100.0
meal,lunch,-20.0
salary,stipend,50.0
```

## Scope

These checks demonstrate syntax validity and representative execution paths. They are not a complete correctness proof, and the original limitations listed in the root README remain present.
