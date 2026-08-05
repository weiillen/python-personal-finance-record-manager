# Python Personal Finance Record Manager

An iterative command-line finance tracker developed across three Python implementations. The project shows the progression from a single balance calculation to persistent transaction storage and then to an object-oriented ledger with hierarchical categories and filtered record views.

> **Source preservation:** The three Python files in `versions/` are the original submitted implementations. They have not been rewritten, reformatted, corrected, or refactored. See [`ORIGINAL_FILE_MANIFEST.tsv`](ORIGINAL_FILE_MANIFEST.tsv) for SHA-256 verification.

## Project progression

| Version | Main capability | Programming concepts demonstrated |
|---|---|---|
| 1. Balance update | Applies one income or expense to a starting balance | Console input, string parsing, numeric conversion, conditional control flow |
| 2. Persistent ledger | Adds, displays, deletes, loads, and saves transaction records | Functions, lists of tuples, file I/O, exception handling, command loop |
| 3. Categorized ledger | Organizes records by nested categories and supports category-based search | Classes, encapsulation, properties, recursion, generators, filtering, persistence |

The versions are retained separately because they document genuine development over time rather than presenting a later rewrite as the original work.

## Repository structure

```text
python-personal-finance-record-manager/
├── README.md
├── ORIGINAL_FILE_MANIFEST.tsv
├── .gitignore
├── docs/
│   ├── SOURCE_PRESERVATION.md
│   ├── VERIFICATION.md
│   └── PUBLICATION_NOTES.md
└── versions/
    ├── 01-balance-update/
    │   ├── README.md
    │   └── 1120006265_TsaiTingYU_hw1.py.py
    ├── 02-persistent-ledger/
    │   ├── README.md
    │   └── 112006265_蔡定宇_hw2.py
    └── 03-categorized-ledger/
        ├── README.md
        └── 112006265_TsaiTingYu_hw3.py
```

## Featured implementation: categorized ledger

The third version is the most complete implementation. It separates individual transactions and collection-level behavior into two classes:

- `Record` stores a category, description, and signed amount.
- `Records` loads, displays, adds, deletes, filters, and saves transactions.
- `Categories` maintains a nested category hierarchy and recursively discovers subcategories.

The built-in category tree is:

```text
expense
  food
    meal
    snack
    drink
  transportation
    bus
    railway
income
  salary
  bonus
```

A record can be entered with a signed amount, for example:

```text
meal lunch -120, salary stipend 5000
```

The program can then display all records or search at a parent-category level. Searching for `expense`, for example, includes records assigned to `meal`, `snack`, `drink`, `bus`, and `railway`.

## Running the programs

All three versions use only the Python standard library.

### Version 1 — one balance update

```bash
cd versions/01-balance-update
python3 1120006265_TsaiTingYU_hw1.py.py
```

### Version 2 — persistent transaction ledger

```bash
cd versions/02-persistent-ledger
python3 112006265_蔡定宇_hw2.py
```

### Version 3 — categorized object-oriented ledger

```bash
cd versions/03-categorized-ledger
python3 112006265_TsaiTingYu_hw3.py
```

Versions 2 and 3 read and write `records.txt` in the directory from which the program is launched. The file is intentionally excluded from Git because it contains user-generated financial records.

## Data representation

### Version 2

```text
<initial balance>
<description>,<signed amount>
```

Example:

```text
1000.0
lunch,-120.0
salary,5000.0
```

### Version 3

```text
<initial balance>
<category>,<description>,<signed amount>
```

Example:

```text
1000.0
meal,lunch,-120.0
salary,stipend,5000.0
```

## Technical observations

This project demonstrates several useful software-development transitions:

1. **From calculation to state:** the first version calculates one updated balance, while later versions preserve a collection of transactions.
2. **From linear flow to commands:** the second version introduces a loop supporting repeated add, view, delete, and exit operations.
3. **From functions to domain objects:** the third version models records and category behavior through classes.
4. **From flat labels to hierarchy:** recursive traversal allows a parent category to include all of its descendants.
5. **From temporary execution to persistence:** records are serialized to a local text file and restored in later sessions.

## Verification

The preserved scripts were syntax-checked with Python 3.13.5. Controlled smoke tests also exercised:

- income/expense balance calculation;
- adding, viewing, and saving a Version 2 transaction;
- adding multiple categorized records in Version 3;
- viewing the category tree;
- filtering records through the parent `expense` category; and
- saving the Version 3 ledger.

Details are recorded in [`docs/VERIFICATION.md`](docs/VERIFICATION.md).

## Known limitations of the original implementations

These are documented rather than silently corrected:

- Version 1 prints `invalid input` for most nonzero starting balances because of its original validation condition.
- Version 1 assumes the transaction type is exactly `expense` or `income`.
- Version 2 stores the starting balance and records, but after reloading it does not immediately recompute the displayed balance from previously saved transactions.
- Version 3 expects every added record to contain exactly three whitespace-separated fields: category, description, and amount.
- The programs use floating-point values for money rather than fixed-point decimal arithmetic.
- The command-line interfaces do not include automated tests or a formal package structure.

These limitations reflect the original stage of development and provide concrete directions for future work.

## Possible future development

Without changing the preserved versions, a separate continuation could add:

- `decimal.Decimal` for currency-safe arithmetic;
- structured JSON or SQLite persistence;
- validation that returns actionable input errors;
- automated unit tests;
- configurable category trees;
- transaction dates and summaries; and
- a graphical or web interface.

## Academic origin and authorship

The programs originated as successive programming exercises. They are included here as evidence of Python fundamentals, file-based persistence, object-oriented modeling, and recursive data traversal. The repository does not claim that the project is a production-ready financial application.

## Privacy

The unchanged source filenames and comments may contain the original student name or identifier. Review [`docs/PUBLICATION_NOTES.md`](docs/PUBLICATION_NOTES.md) before making the repository public.
