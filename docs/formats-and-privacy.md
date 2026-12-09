# Formats, privacy and safe sample data

## Format notes

| Format | Typical use | Checks to make |
|---|---|---|
| JSON | API payloads and configuration | Double quotes, valid commas, correct nesting |
| CSV | Tables and spreadsheet exports | Delimiter, consistent column count, quoting and encoding |
| XML | Structured documents and feeds | Well-formed tags, nesting and attributes |
| YAML | Human-readable configuration | Indentation and parser-specific syntax |
| SQL | Queries and database examples | Syntax, identifiers and dialect-specific functions |
| Regex | Pattern matching and extraction | Escaping, anchors, groups and test cases |
| Plain text | Notes, logs and comparisons | Encoding, line endings and whitespace |

The helper script in this repository validates JSON, CSV and XML. It does not currently parse YAML or validate application-specific schemas.

## Safe sample-data rules

- Use invented names and reserved domains such as `example.com`.
- Do not publish real email addresses, phone numbers, home addresses or account identifiers.
- Never include passwords, API keys, access tokens, private keys or production credentials.
- Avoid real medical, financial, employment or customer records.
- Do not assume that a tool processes data locally. Check its own privacy and processing notice.

Toolsera's website includes both server-processed tools and browser-based calculators. The processing method can vary by tool. Read the relevant page and [privacy policy](https://toolsera.tools/privacy) before submitting anything non-public.
