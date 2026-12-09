# JSON formatting and validation workflow

Use [`sample.json`](../examples/sample-inputs/sample.json) to practise reading, validating and formatting a nested JSON document.

## Try it

1. Open [Toolsera JSON Formatter & Validator](https://toolsera.tools/tools/json-format).
2. Copy the contents of `sample.json` into the input.
3. Run the formatter and inspect the nested `items` array and `metadata` object.
4. Try this intentionally invalid snippet to see how strict JSON syntax works:

```json
{'name': 'Demo item', "active": true,}
```

5. Correct the single quotes and remove the trailing comma:

```json
{"name": "Demo item", "active": true}
```

## Common JSON mistakes

- Keys and string values must use double quotes.
- JSON does not support comments.
- A trailing comma after the final array item or object property is invalid.
- `NaN` and `undefined` are not valid JSON values.
- Keep numbers as numbers rather than quoting them unless the receiving schema expects strings.

Formatting changes whitespace and indentation. It should not change values or array order. If you enable key sorting, object-key order may change.

## Local validation

```bash
python scripts/validate_sample.py examples/sample-inputs/sample.json
```

The local script checks syntax; it does not validate your application's schema or business rules.
