# Toolsera Companion: Free Sample Data, Developer Utilities & Practical Guides

[![Validate sample files](https://github.com/AmeyS0712/toolsera-tools-companion/actions/workflows/validate.yml/badge.svg)](https://github.com/AmeyS0712/toolsera-tools-companion/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

A practical, open collection of **sample JSON, CSV, XML, YAML, SQL, regex and text files**, lightweight validation scripts, and workflow notes for developers, students, analysts, health learners and construction estimators.

This repository accompanies **[Toolsera](https://toolsera.tools/)**, a collection of free online tools, calculators, converters and learning resources. Use the sample files here to practise common data-cleaning and formatting tasks, then open the relevant Toolsera utility when you want a quick browser-based workflow.

**No account is required to use Toolsera.** Review each tool's page for supported inputs, processing details and limitations before submitting real data.

> This is an independent companion resource maintained for the Toolsera project. The sample data is fictional and intended for learning, demos and testing only. Do not use it as real customer, financial or operational data.

## Start here

| Your task | Try this | Sample |
|---|---|---|
| Format or validate JSON | [JSON Formatter & Validator](https://toolsera.tools/tools/json-format) | [`sample.json`](examples/sample-inputs/sample.json) |
| Create a QR code for a link or text | [QR Code Generator](https://toolsera.tools/tools/qr-generate) | [`qr-payload-examples.txt`](examples/sample-inputs/qr-payload-examples.txt) |
| Calculate a loan instalment | [EMI Calculator](https://toolsera.tools/tools/emi-calc) | [`loan-scenarios.csv`](examples/sample-inputs/loan-scenarios.csv) |
| Work out percentages | [Percentage Calculator](https://toolsera.tools/tools/percentage-calc) | [`percentage-examples.csv`](examples/sample-inputs/percentage-examples.csv) |
| Count words and characters | [Word & Character Counter](https://toolsera.tools/tools/text-count) | [`sample-article.txt`](examples/sample-inputs/sample-article.txt) |
| Convert measurements | [Unit Converter](https://toolsera.tools/tools/unit-convert) | [`unit-conversion-cases.csv`](examples/sample-inputs/unit-conversion-cases.csv) |
| Explore health estimates | [Health & Fitness Calculators](https://toolsera.tools/health-fitness) | [`health-fitness-scenarios.csv`](examples/sample-inputs/health-fitness-scenarios.csv) |
| Estimate concrete volume | [Concrete Volume Calculator](https://toolsera.tools/calculators/concrete-volume) | [`construction-quantity-scenarios.csv`](examples/sample-inputs/construction-quantity-scenarios.csv) |
| Estimate reinforcement weight | [Rebar Weight Calculator](https://toolsera.tools/calculators/steel-weight) | [`rebar-estimates.csv`](examples/sample-inputs/rebar-estimates.csv) |
| Estimate brick quantities | [Brick Calculator](https://toolsera.tools/calculators/brick-calculator) | [`brick-wall-scenarios.csv`](examples/sample-inputs/brick-wall-scenarios.csv) |
| Compare finance assumptions | [Finance calculators](https://toolsera.tools/calculators) | [`finance-scenarios.csv`](examples/sample-inputs/finance-scenarios.csv) |
| Clean or transform tabular data | [Spreadsheet & Data Tools](https://toolsera.tools/category/data) | [`messy-contacts.csv`](examples/sample-inputs/messy-contacts.csv) |
| Browse all available utilities | [All Toolsera Tools](https://toolsera.tools/tools) | — |

## What's included

- **Sample inputs:** intentionally small, fictional datasets for practising common workflows.
- **Sample outputs:** examples of what a cleaned or transformed result can look like.
- **Python helpers:** dependency-free scripts to validate JSON, CSV and XML files and compare text files.
- **Guides:** practical steps, common mistakes, privacy reminders and suggested tool workflows.
- **Contribution templates:** a clear way to suggest better examples, fixes and new workflows.

## Quick start

Clone the repository:

```bash
git clone https://github.com/AmeyS0712/toolsera-tools-companion.git
cd toolsera-tools-companion
```

Run the sample validator with Python 3.9 or later:

```bash
python scripts/validate_sample.py examples/sample-inputs/sample.json
python scripts/validate_sample.py examples/sample-inputs/messy-contacts.csv
python scripts/validate_sample.py examples/sample-inputs/sample.xml
```

Compare two text files:

```bash
python scripts/compare_text.py examples/sample-inputs/before.txt examples/sample-inputs/after.txt
```

No third-party Python packages are required.

## Sample files

| File | What it demonstrates |
|---|---|
| [`sample.json`](examples/sample-inputs/sample.json) | Nested objects, arrays, booleans, numbers and strings |
| [`messy-contacts.csv`](examples/sample-inputs/messy-contacts.csv) | Whitespace, inconsistent casing, blank cells and duplicate-like rows |
| [`loan-scenarios.csv`](examples/sample-inputs/loan-scenarios.csv) | Fictional loan inputs for EMI practice |
| [`percentage-examples.csv`](examples/sample-inputs/percentage-examples.csv) | Percentage-of, change, increase and decrease examples |
| [`unit-conversion-cases.csv`](examples/sample-inputs/unit-conversion-cases.csv) | Measurement conversion practice cases |
| [`sample.xml`](examples/sample-inputs/sample.xml) | A small nested XML document |
| [`sample.yaml`](examples/sample-inputs/sample.yaml) | Human-readable configuration-style data |
| [`before.txt`](examples/sample-inputs/before.txt) and [`after.txt`](examples/sample-inputs/after.txt) | A simple text-cleanup and comparison exercise |
| [`qr-payload-examples.txt`](examples/sample-inputs/qr-payload-examples.txt) | Safe example payloads for QR-code testing |
| [`sample-article.txt`](examples/sample-inputs/sample-article.txt) | Text for word-count and readability exercises |

Expected outputs are provided in [`examples/sample-outputs/`](examples/sample-outputs/). They are illustrative, not a guarantee that every external tool will produce byte-for-byte identical formatting.

## Guides

- [Getting started: sample-to-result workflow](docs/getting-started.md)
- [JSON formatting and validation](docs/json-workflow.md)
- [Cleaning and checking CSV data](docs/csv-workflow.md)
- [Text comparison and cleanup](docs/text-workflow.md)
- [Health, construction and finance examples](docs/health-construction-finance.md)
- [Formats, privacy and safe sample data](docs/formats-and-privacy.md)
- [Health, construction and finance examples](docs/health-construction-finance.md)
- [Sharing Toolsera links and embedding guidance](docs/sharing-and-embedding.md)
- [GitHub repository setup and discovery checklist](docs/github-discovery.md)

## Health, construction and finance calculators

- **Health & Fitness:** [BMI, body fat, BMR, daily calorie needs, activity estimates, running pace and cycle-date estimates](https://toolsera.tools/health-fitness). See the [health formula references](https://toolsera.tools/health-fitness/references).
- **Construction:** [Concrete volume](https://toolsera.tools/calculators/concrete-volume), [brick quantity](https://toolsera.tools/calculators/brick-calculator) and [rebar weight](https://toolsera.tools/calculators/steel-weight), with more quantity calculators in the directory.
- **Finance:** [EMI](https://toolsera.tools/tools/emi-calc), [SIP](https://toolsera.tools/calculators/sip-calculator), [compound interest](https://toolsera.tools/calculators/compound-interest-calculator) and [home loan EMI](https://toolsera.tools/calculators/home-loan-calculator).

Health outputs are estimates, not medical advice. Construction outputs are preliminary quantity estimates, not structural design or procurement specifications. Finance outputs are assumption-based illustrations, not investment advice or guaranteed returns.

## Explore Toolsera by task

Toolsera groups focused utilities so you can go directly to the workflow you need:

- [Developer tools](https://toolsera.tools/tools) — format, validate, minify and inspect common code and data formats.
- [Spreadsheet and data tools](https://toolsera.tools/category/data) — convert and clean CSV, TSV, JSON and XML data.
- [Text and writing utilities](https://toolsera.tools/tools) — count, clean, compare and transform text.
- [Converters](https://toolsera.tools/converters) — convert common measurement and data formats.
- [Everyday calculators](https://toolsera.tools/category/calculators) — percentages, discounts, taxes, dates, age and other everyday calculations.
- [Guides and worked examples](https://toolsera.tools/guides) — practical explanations that connect a task to the relevant tool.
- [About Toolsera](https://toolsera.tools/about) — product overview and service information.

## Privacy and responsible use

The examples in this repository are synthetic. Keep it that way when contributing: do not add real names, email addresses, phone numbers, account identifiers, API keys, access tokens, health records or customer exports.

Toolsera's processing model can differ by tool. Some tools send submitted content to the server for processing, while certain calculators run in the browser. Check the individual tool page and [Toolsera's privacy policy](https://toolsera.tools/privacy) before using any service with non-public information. When in doubt, use dummy data.

## Contributing

Suggestions are welcome: better edge-case samples, clearer guides, bug reports and small dependency-free helper scripts.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Open an issue using one of the [issue templates](.github/ISSUE_TEMPLATE/).
3. Keep examples small, synthetic, documented and easy to reproduce.
4. Run the validator locally before opening a pull request.

## Project links

- **Website:** https://toolsera.tools/
- **All tools:** https://toolsera.tools/tools
- **Guides:** https://toolsera.tools/guides
- **Issues:** use the repository's Issues tab
- **License:** [MIT](LICENSE)

If this repository helped with a workflow, consider starring it, sharing it with a colleague, or contributing an additional reusable sample. Please link to the specific guide or sample that was useful rather than adding unrelated promotional links.

---

*Toolsera Companion is a practical learning and testing resource. It is not an official standard, a data-quality certification, financial advice or a substitute for validating important production data.*
