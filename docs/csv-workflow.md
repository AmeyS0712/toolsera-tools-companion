# Cleaning and checking CSV data

Use [`messy-contacts.csv`](../examples/sample-inputs/messy-contacts.csv) as a small fictional example. It includes leading and trailing spaces, inconsistent capitalization, an empty email cell, a blank status and a repeated-looking record.

## Suggested workflow

1. Open [Toolsera Spreadsheet & Data Tools](https://toolsera.tools/category/data).
2. Choose a CSV cleaner or duplicate-row utility that matches the task.
3. Inspect the header row and confirm that the delimiter is a comma.
4. Trim whitespace and normalize labels only when that is appropriate for your dataset.
5. Decide how blank values should be handled; do not automatically replace them with guesses.
6. Review potential duplicates before deleting anything. Two rows with the same name are not necessarily the same person.
7. Compare the output with the original and keep a backup.

An illustrative trimmed output is in [`cleaned-contacts.csv`](../examples/sample-outputs/cleaned-contacts.csv). It does not remove the repeated-looking record because duplicate identity requires a rule chosen by the data owner.

## Validate the file locally

```bash
python scripts/validate_sample.py examples/sample-inputs/messy-contacts.csv
```

The script checks that each data row has the same number of columns as the header. It does not check email validity or determine whether records are duplicates.
