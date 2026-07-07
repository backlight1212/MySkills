# Notion Auto-Format — Reference

Complete Notion-flavored Markdown syntax for use when reformatting pages.

## Rich Text Formatting

```markdown
**bold**
*italic*
~~strikethrough~~
<span underline="true">underline</span>
`inline code`
[Link text](URL)
<span color="blue">colored text</span>
```

## Headings

```markdown
# Heading 1
## Heading 2
### Heading 3
#### Heading 4
```

For colored headings: `## Heading {color="blue"}`

## Lists

```markdown
- Bullet item
	- Nested bullet
1. Numbered item
	1. Nested numbered
- [ ] To-do unchecked
- [x] To-do checked
```

## Callouts

```markdown
<callout icon="💡" color="yellow">
	Rich text content
	Nested content
</callout>
```

Colors: `gray`, `brown`, `orange`, `yellow`, `green`, `blue`, `purple`, `pink`, `red`, `default`

## Dividers

```markdown
---
```

## Tables

```markdown
<table header-row="true">
	<tr>
		<th>Column 1</th>
		<th>Column 2</th>
	</tr>
	<tr>
		<td>Data</td>
		<td>Data</td>
	</tr>
</table>
```

**Table cells only support rich text** — use Notion-flavored Markdown directly inside `<td>`/`<th>` (e.g. `**bold**`, `*italic*`, `[link](url)`, `<span color="blue">`). Do NOT use raw HTML formatting tags (`<strong>`, `<b>`, `<em>`, etc.) inside cells. Do NOT escape Markdown syntax with backslashes inside cells — `**bold**` is correct, `\<strong\>bold\</strong\>` renders as literal text.

With column colors:

```markdown
<table header-row="true">
	<colgroup>
		<col color="gray">
		<col color="blue">
	</colgroup>
	<tr>
		<th>Name</th>
		<th>Value</th>
	</tr>
	<tr>
		<td>Item</td>
		<td>100</td>
	</tr>
</table>
```

## Toggles

```markdown
<details>
<summary>Click to expand</summary>
	Hidden content
</details>
```

Toggle headings (heading + collapsible content):

```markdown
### Section Title {toggle="true"}
	Collapsible content under this heading
```

## Code Blocks

```markdown
```python
def main():
    print("hello")
```
```

Supported languages: python, javascript, typescript, bash, sql, json, yaml, mermaid, etc. Use `mermaid` for diagrams.

## Multi-line Code

Use `<br>` for line breaks inside inline code (not regular newlines):

```markdown
`Line 1<br>Line 2<br>Line 3`
```

## Equations

```markdown
$$
\int_0^\infty e^{-x} dx
$$

Inline: $`E = mc^2`$
```

## Quotes

```markdown
> Single line quote

> Line 1<br>Line 2<br>Line 3
```

## Columns

```markdown
<columns>
	<column>
		Left column content
	</column>
	<column>
		Right column content
	</column>
</columns>
```

## Images

```markdown
![Caption](https://example.com/image.png)

<video src="https://example.com/video.mp4">Caption</video>
```

## Mentions

```markdown
<mention-page url="{{URL}}">Page Title</mention-page>
<mention-user url="{{URL}}">User Name</mention-user>
<mention-date start="2024-01-15"/>
```

## Colors Reference

### Text Colors

`gray`, `brown`, `orange`, `yellow`, `green`, `blue`, `purple`, `pink`, `red`

### Background Colors

`gray_bg`, `brown_bg`, `orange_bg`, `yellow_bg`, `green_bg`, `blue_bg`, `purple_bg`, `pink_bg`, `red_bg`

Usage: `{color="blue"}` on block first line, or `<span color="blue">text</span>` inline.

## Special Characters

Escape with backslash: `\ * ~ ` $ [ ] < > { } | ^`

## Mermaid Diagrams

```markdown
```mermaid
graph TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Action]
    B -->|No| D[End]
```
```

In node labels with special characters, use double quotes and `<br>` for line breaks:

```mermaid
A["Notion (App + API)"]
A["Step 1<br>Step 2"]
```
