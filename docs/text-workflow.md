# Text cleanup and comparison

Use [`before.txt`](../examples/sample-inputs/before.txt) and [`after.txt`](../examples/sample-inputs/after.txt) to practise finding edits.

## Compare locally

```bash
python scripts/compare_text.py examples/sample-inputs/before.txt examples/sample-inputs/after.txt
```

The script prints a unified diff. Lines beginning with `-` are from the first file; lines beginning with `+` are from the second.

## Try browser-based text utilities

- [Word & Character Counter](https://toolsera.tools/tools/text-count) — count words, characters, sentences and paragraphs.
- [All Toolsera tools](https://toolsera.tools/tools) — find text cleanup, sorting, find-and-replace and other utilities.

## Review before replacing text

Whitespace cleanup can change meaning in code, CSV data, fixed-width formats and some documents. Always inspect the output and retain the original when the exact spacing matters.
