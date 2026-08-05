# Version 2 — Persistent Transaction Ledger

This version expands the one-transaction calculator into a command-driven ledger. It supports adding, viewing, and deleting signed transactions and saves the records to `records.txt` when the user exits.

## Run

```bash
python3 112006265_蔡定宇_hw2.py
```

Available commands:

```text
add
view
delete
exit
```

## Concepts demonstrated

- decomposition into functions;
- lists of transaction tuples;
- repeated command processing with a loop;
- file loading and saving;
- exception handling; and
- formatted tabular output.

## Generated data

The program creates `records.txt` in the current working directory. That file is ignored by Git because it is runtime data rather than source code.

## Preservation note

The source is byte-for-byte unchanged. Behavioral limitations are described in the repository-level documentation rather than repaired in place.
