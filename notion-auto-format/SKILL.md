---
name: notion-auto-format
description: Automatically reformat and beautify Notion page content. Normalizes headings, lists, spacing, callouts, dividers, tables, and code blocks. Use when user asks to format, beautify, tidy, or clean up a Notion page.
---

# Notion Auto-Format

Automatically reformat an existing Notion page to a clean, consistent style.

## Workflow

### Step 1: Fetch the page

Use `notion-fetch` to retrieve the page content.

### Step 2: Analyze the content

Assess what formatting issues exist:

- Heading levels are missing or inconsistent
- Body text lacks structure (no headings, wall of text)
- List items are incomplete or malformed
- Page has no visual hierarchy (missing dividers, callouts, toggles)
- Table formatting needs fixing
- Excess empty lines or spacing inconsistencies

### Step 3: Apply formatting

Use `notion-update-page` with `update_content` (preferred) or `replace_content`.

Prefer `update_content` with targeted `content_updates` when only specific sections need fixing. Use `replace_content` only when the page needs a full rewrite.

### Step 4: Verify

After the update, confirm changes back to the user and note what was improved.

## Formatting Standards

Follow these conventions when reformatting. For complete syntax, see [reference.md](reference.md).

### Heading Structure

Use a logical h1 → h2 → h3 hierarchy. Every page should start with a single h1 (the page title), followed by h2 sections, with h3 subsections inside them.

```
# Page Title

## Section 1

### Subsection 1.1

## Section 2
```

### Lists

- Use `-` for bullet lists
- Use `1.` for numbered lists
- List items must contain inline rich text — never leave them empty

### Spacing

Notion renders blocks with proper spacing automatically. Use `<empty-block/>` on its own line for deliberate empty lines. Avoid using blank lines for visual separation — use dividers or callouts instead.

### Callouts

Use callouts to highlight important information:

```markdown
<callout icon="💡" color="yellow">
Important note here
</callout>
```

### Dividers

Use `---` to visually separate major sections.

### Code Blocks

Always specify the language:

```markdown
```python
def hello():
    print("world")
```
```

### Tables

Use tables for structured data. Always set `header-row="true"` if the first row is a header.

### Toggles

Use toggles to collapse secondary or detailed information:

```markdown
<details>
<summary>Additional details</summary>
	Hidden content here
</details>
```

### Colors

Available text colors: `gray`, `brown`, `orange`, `yellow`, `green`, `blue`, `purple`, `pink`, `red`
Background colors: `gray_bg`, `brown_bg`, `orange_bg`, `yellow_bg`, `green_bg`, `blue_bg`, `purple_bg`, `pink_bg`, `red_bg`

Apply colors sparingly — for highlighting key terms or warnings.

### Text Formatting

| Style | Syntax |
|-------|--------|
| Bold | `**text**` |
| Italic | `*text*` |
| Strikethrough | `~~text~~` |
| Underline | `<span underline="true">text</span>` |
| Inline code | `` `code` `` |

## Common Transformations

### Wall of text → Structured sections

Split long paragraphs into headed sections with dividers between them.

### Flat list → Hierarchical structure

Group related items and add section headings.

### Inconsistent headings → Consistent hierarchy

Ensure h1 appears once at the top, h2 for main sections, h3 for subsections.

### No visual hierarchy → Callouts + dividers

Add callouts for key points, dividers between major sections.
