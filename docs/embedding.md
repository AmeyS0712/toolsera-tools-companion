# Embed Toolsera calculators and guides

Add a working calculator or a step-by-step guide to any page that accepts HTML. It is a single iframe: no script, package or API key.

- Live gallery: <https://toolsera.tools/embed>
- Developer reference: <https://toolsera.tools/embed-docs>
- Machine-readable catalog: <https://toolsera.tools/embed/catalog.json>

## URL patterns

```text
Calculator: https://toolsera.tools/embed/{id}
Guide:      https://toolsera.tools/embed/guides/{slug}
```

Use only IDs and slugs listed in the catalog.

## Calculator snippet

```html
<iframe src="https://toolsera.tools/embed/circle" title="Circle calculator" loading="lazy" style="width:100%;min-height:430px;border:0;border-radius:14px" referrerpolicy="strict-origin-when-cross-origin"></iframe>
```

| Widget ID | What it works out |
|---|---|
| `circle` | Area, circumference and diameter from a radius |
| `rectangle` | Area, perimeter and diagonal from length and width |
| `cube` | Volume, surface area and diagonals from a side length |
| `sphere` | Volume, surface area and diameter from a radius |
| `age-on-date` | Exact age on a chosen date |
| `marks-percentage` | Marks percentage and grade |
| `paint-calculator` | Paint quantity from room dimensions and coats |

The catalog is the current list; this table may lag behind it.

## Guide snippet

```html
<iframe src="https://toolsera.tools/embed/guides/how-emi-is-calculated" title="How EMI is calculated" loading="lazy" style="width:100%;height:640px;border:1px solid #e5e7eb;border-radius:14px" referrerpolicy="strict-origin-when-cross-origin"></iframe>
```

## Terms

- Free to use, with no API key, account or fee.
- Keep the "Powered by Toolsera" credit and the links inside the frame visible.
- Use the iframe as published. Do not copy calculator or guide content into your own pages.
- Calculator widgets work out results in the visitor's browser; typed values are not sent to Toolsera.
- Results are estimates for general information, not professional advice.

The MIT license of this repository covers its sample files and code, not the content served inside the frames.

## Current limits

- The frames do not resize themselves; set `min-height` or `height`.
- URL parameters for theme, units or starting values are not supported.
- If your site sets a Content Security Policy, allow `https://toolsera.tools` in `frame-src`.

## Examples

- [Plain HTML page](../examples/embed/calculator.html)
- [React component](../examples/embed/ToolseraEmbed.jsx)
- [WordPress and site builders](../examples/embed/wordpress.md)
