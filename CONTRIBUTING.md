# Contributing

Thanks for helping improve Toolsera Companion. Contributions should make the repository more useful as a standalone resource, not simply add promotional links.

## Useful contributions

- Small, synthetic sample files that demonstrate a specific edge case.
- Reproducible examples with a clear input, expected result and explanation.
- Improvements to the dependency-free Python helper scripts.
- Practical guides that explain when a workflow is useful and how to verify its result.
- Accessible, privacy-preserving playground features with no unnecessary runtime dependencies.
- Accessibility, spelling, documentation and usability fixes.

## Before submitting

- Never include real personal data, customer exports, credentials, tokens or confidential business information.
- Keep sample files small and use fictional names and reserved example domains such as `example.com`.
- Explain the purpose of each new sample and add it to the README table when appropriate.
- Do not claim a Toolsera feature exists unless it is available on the live website.
- Do not add keyword-stuffed text, automated backlink lists, link exchanges or unrelated promotional content.
- Prefer Python standard-library functionality for helper scripts.

## Local checks

```bash
python scripts/validate_sample.py examples/sample-inputs/sample.json
python scripts/validate_sample.py examples/sample-inputs/messy-contacts.csv
python scripts/validate_sample.py examples/sample-inputs/sample.xml
python scripts/compare_text.py examples/sample-inputs/before.txt examples/sample-inputs/after.txt
```

## Add a paired sample

1. Put the input in `examples/sample-inputs/`.
2. Put its expected output or explanation in `examples/sample-outputs/`.
3. Document assumptions, units, rounding and limitations.
4. Add supported JSON, CSV or XML files to the validation workflow.
5. For health, finance and construction examples, include the appropriate safety and professional-review limitations.

Pull requests should describe the problem, the change and how it was tested.
