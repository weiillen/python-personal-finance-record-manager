# Version 3 — Categorized Object-Oriented Ledger

This is the most developed version of the project. It introduces `Record`, `Records`, and `Categories` classes, supports multiple records in a single add command, and filters transactions using a nested category hierarchy.

## Run

```bash
python3 112006265_TsaiTingYu_hw3.py
```

Available commands:

```text
add
view
delete
view categories
find
exit
```

Example record input:

```text
meal lunch -120, salary stipend 5000
```

## Concepts demonstrated

- object-oriented design;
- encapsulated attributes and properties;
- recursive traversal of nested lists;
- generator-based subcategory discovery;
- functional filtering with `filter` and `lambda`;
- persistent text-file storage; and
- formatted record summaries.

## Preservation note

The source is byte-for-byte unchanged. No validation, algorithms, comments, formatting, or output messages were modified for this portfolio.
