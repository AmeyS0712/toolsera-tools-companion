# Formats and helper-script scope

| File type | Local helper support | Notes |
|---|---:|---|
| JSON | Yes | Parsed with Python's standard `json` module |
| CSV | Yes | Checks non-empty input and consistent row widths |
| XML | Yes | Checks well-formed XML syntax |
| YAML | No | Included as a reading example; use a YAML parser for validation |
| SQL | No | Included as a query-formatting example |
| Regex | No | Included as pattern and test-data examples |
| TXT | Compare only | Unified diff between two UTF-8 files |

The scripts are lightweight learning aids, not production-grade data-quality validators. They do not enforce schemas, domain rules, encoding policies beyond UTF-8, or the correctness of business values.
