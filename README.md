# Toolsera Companion

**Free sample datasets, calculator examples, developer utilities and practical guides.**

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Sample data](https://img.shields.io/badge/data-fictional%20%26%20open-brightgreen.svg)](examples/)

A practical, open collection of **JSON, CSV, XML, YAML, SQL, regex and text examples** for developers, students, analysts, health learners and construction estimators. Includes sample inputs, expected outputs, lightweight Python helpers and step-by-step workflow notes.

This companion project connects reusable examples with **[Toolsera](https://toolsera.tools/)** — free online tools, calculators, converters and learning resources. Start with sample data, understand the expected result, then try the relevant browser-based utility.

> **Sample-data notice:** All records are fictional and for learning, demos and testing only. Health and finance calculations are illustrative estimates, not medical, investment, tax or financial advice. Construction quantities are preliminary examples, not engineering or structural specifications.

## Explore by task

| Need | Toolsera utility | Sample input | Example output |
|---|---|---|---|
| Format and validate JSON | [JSON Formatter](https://toolsera.tools/tools/json-format) | [sample.json](examples/sample-inputs/sample.json) | [formatted JSON](examples/sample-outputs/formatted.json) |
| Inspect an API response | [Developer tools](https://toolsera.tools/category/developer) | [developer-api-response.json](examples/sample-inputs/developer-api-response.json) | [formatted response](examples/sample-outputs/formatted-api-response.json) |
| Test regular expressions | [Developer tools](https://toolsera.tools/category/developer) | [regex-test-cases.csv](examples/sample-inputs/regex-test-cases.csv) | [expected matches](examples/sample-outputs/regex-test-results.csv) |
| Query sample SQL data | [Developer tools](https://toolsera.tools/category/developer) | [developer-sql-query.sql](examples/sample-inputs/developer-sql-query.sql) | [query explanation](examples/sample-outputs/sql-query-explanation.md) |
| Estimate BMI, calories and pace | [Health & fitness tools](https://toolsera.tools/health-fitness) | [health-fitness-scenarios.csv](examples/sample-inputs/health-fitness-scenarios.csv) | [illustrative estimates](examples/sample-outputs/health-fitness-estimates.csv) |
| Estimate concrete volume | [Concrete volume calculator](https://toolsera.tools/calculators/concrete-volume) | [construction-quantity-scenarios.csv](examples/sample-inputs/construction-quantity-scenarios.csv) | [volume estimates](examples/sample-outputs/construction-volume-estimates.csv) |
| Estimate brick quantities | [Construction calculators](https://toolsera.tools/calculators) | [brick-wall-scenarios.csv](examples/sample-inputs/brick-wall-scenarios.csv) | [brick estimates](examples/sample-outputs/brick-quantity-estimates.csv) |
| Estimate reinforcement weight | [Steel weight calculator](https://toolsera.tools/calculators/steel-weight) | [rebar-estimates.csv](examples/sample-inputs/rebar-estimates.csv) | [calculated weight estimates](examples/sample-outputs/rebar-weight-estimates.csv) |
| Compare loan and investment scenarios | [Finance calculators](https://toolsera.tools/calculators) | [finance-scenarios.csv](examples/sample-inputs/finance-scenarios.csv) | [illustrative calculations](examples/sample-outputs/finance-calculation-results.csv) |
| Calculate a loan EMI | [Finance calculators](https://toolsera.tools/calculators) | [loan-scenarios.csv](examples/sample-inputs/loan-scenarios.csv) | [EMI results](examples/sample-outputs/loan-emi-results.csv) |
| Work through percentage examples | [Calculators](https://toolsera.tools/calculators) | [percentage-examples.csv](examples/sample-inputs/percentage-examples.csv) | [calculated results](examples/sample-outputs/percentage-results.csv) |
| Convert common units | [Unit converter](https://toolsera.tools/tools/unit-convert) | [unit-conversion-cases.csv](examples/sample-inputs/unit-conversion-cases.csv) | [reference conversions](examples/sample-outputs/unit-conversion-results.csv) |
| Clean a CSV contact list | [Data tools](https://toolsera.tools/category/data) | [messy-contacts.csv](examples/sample-inputs/messy-contacts.csv) | [cleaned example](examples/sample-outputs/cleaned-contacts.csv) |
| Create a QR code | [QR Code Generator](https://toolsera.tools/tools/qr-generate) | [QR payloads](examples/sample-inputs/qr-payload-examples.txt) | [payload reference](examples/sample-outputs/qr-payload-reference.txt) |
| Compare text revisions | [Text tools](https://toolsera.tools/category/text) | [before.txt](examples/sample-inputs/before.txt) / [after.txt](examples/sample-inputs/after.txt) | [comparison summary](examples/sample-outputs/text-comparison-summary.md) |

## Embed calculators and guides

Put a Toolsera calculator or guide on your own site with one iframe, free and without an API key:

```html
<iframe src="https://toolsera.tools/embed/circle" title="Circle calculator" loading="lazy" style="width:100%;min-height:430px;border:0;border-radius:14px" referrerpolicy="strict-origin-when-cross-origin"></iframe>
```

See the [embedding guide](docs/embedding.md), the [examples](examples/embed/), the [developer reference](https://toolsera.tools/embed-docs) or the [JSON catalog](https://toolsera.tools/embed/catalog.json). Keep the "Powered by Toolsera" credit visible.

## Interactive browser playground

Try JSON formatting, CSV preview, text comparison and regex matching in a small static page. The demos run locally in your browser and do not upload pasted input.

- Source files: [`playground/`](playground/)
- Deployment: the included `Deploy playground to GitHub Pages` workflow publishes the `playground/` directory. In repository Settings → Pages, select **GitHub Actions** as the source if prompted.
- After deployment, GitHub displays the published URL in the Pages environment and workflow run.

## What is included?

- **Sample inputs:** compact, fictional datasets with realistic edge cases.
- **Expected outputs:** paired examples for calculations, formatting, data cleanup, regex matching, QR payloads and text comparisons; notes explain cases where results depend on external data.
- **Python helpers:** dependency-free JSON, CSV and XML validation plus text-file comparison.
- **Practical guides:** workflows, common mistakes, assumptions and privacy reminders.
- **Contribution templates:** a way to suggest new examples and improvements.

## Quick start

Browse and download files directly from GitHub, or use the repository's **Code → Download ZIP** option. To run the helper scripts locally, extract the repository and use Python 3.9 or later:

```bash
python scripts/validate_sample.py examples/sample-inputs/sample.json
python scripts/validate_sample.py examples/sample-inputs/messy-contacts.csv
python scripts/validate_sample.py examples/sample-inputs/sample.xml

python scripts/compare_text.py examples/sample-inputs/before.txt examples/sample-inputs/after.txt
```

No third-party Python packages are required.

## Browse the repository

| Folder | Contents |
|---|---|
| [`examples/sample-inputs/`](examples/sample-inputs/) | Original practice datasets |
| [`examples/sample-outputs/`](examples/sample-outputs/) | Expected results and worked examples |
| [`docs/`](docs/) | Workflow guides, privacy notes and publishing checklist |
| [`scripts/`](scripts/) | Local validation and comparison helpers |
| [`playground/`](playground/) | Browser-based JSON, CSV, text and regex demos |
| [`.github/`](.github/) | Issue templates and automated sample validation |

## Guides

- [Getting started](docs/getting-started.md)
- [Embed calculators and guides](docs/embedding.md)
- [JSON formatting and validation](docs/json-workflow.md)
- [Cleaning and checking CSV data](docs/csv-workflow.md)
- [Text comparison and cleanup](docs/text-workflow.md)
- [Health, construction and finance examples](docs/health-construction-finance.md)
- [Developer reference examples](docs/developer-reference.md)
- [Formats, privacy and safe sample data](docs/formats-and-privacy.md)
- [Sharing Toolsera links and embedding guidance](docs/sharing-and-embedding.md)
- [GitHub repository setup and discovery](docs/github-discovery.md)

## More Toolsera resources

- [All online tools](https://toolsera.tools/tools)
- [Developer tools](https://toolsera.tools/category/developer)
- [Health and fitness](https://toolsera.tools/health-fitness)
- [Construction and finance calculators](https://toolsera.tools/calculators)
- [Data tools](https://toolsera.tools/category/data)
- [Text tools](https://toolsera.tools/category/text)
- [Guides and tutorials](https://toolsera.tools/guides)
- [About Toolsera](https://toolsera.tools/about)

## Privacy and responsible use

Use the synthetic examples in this repository when learning or testing. Do not commit real names, email addresses, phone numbers, account identifiers, API keys, access tokens, health records or customer exports.

Toolsera's processing model can vary by utility. Check the individual tool page and [privacy policy](https://toolsera.tools/privacy) before submitting non-public information. When in doubt, use dummy data.

## Contributing

Contributions are welcome when they make the repository more useful as a standalone resource: new edge-case datasets, clearer explanations, reproducible bug reports and small helper scripts.

Read [CONTRIBUTING.md](CONTRIBUTING.md), keep sample data fictional, and run the local validation scripts before submitting a pull request.

## Project information

- Website: [toolsera.tools](https://toolsera.tools/)
- License: [MIT](LICENSE)
- Citation metadata: [CITATION.cff](CITATION.cff)

If a sample or guide helps with a real task, consider starring the repository or sharing the specific resource with someone who may find it useful. Please use relevant links in context; avoid unrelated promotional posts, hidden links or artificial link schemes.
