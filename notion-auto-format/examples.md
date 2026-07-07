# Notion Auto-Format — Examples

## Example 1: Wall of text with no structure

**Before (raw content):**
```
This is a long paragraph that goes on and on. It has no structure whatsoever. The page has been written in one big block of text. We need to reorganize it into proper sections with headings and visual hierarchy.

Section A content: important information about the topic.
Section B content: another important section with details.
Section C content: final section wrapping up.
```

**After (formatted):**
```
# Page Title

This is a long paragraph that introduces the topic. It provides context and sets the stage for the detailed sections that follow.

---

## Section A

Important information about the topic.

<callout icon="📌" color="blue">
Key point highlighted here
</callout>

## Section B

Another important section with detailed information.

### Subsection B.1

Specific details under this subsection.

## Section C

Final section wrapping up with conclusions.

---

*Last updated: <mention-date start="2026-06-29"/>*
```

---

## Example 2: Fixing inconsistent heading levels

**Before:**
```
# My Document

### This is a subsection
Body text here

## This is a section

##### This is too deep
More text

# Another top-level heading
```

**After:**
```
# My Document

## This is a section

### This is a subsection
Body text here

## Another section

### Deeper subsection
More text
```

---

## Example 3: Improving a technical documentation page

**Before:**
```
API Documentation
some text
- endpoint1
- endpoint2
- endpoint3

code: const x = 1

**Important notes:**
note 1
note 2
```

**After:**
```
# API Documentation

Overview of available endpoints and usage.

---

## Endpoints

- `/users` — User management
- `/products` — Product catalog
- `/orders` — Order processing

## Code Example

```javascript
const response = await fetch('/api/users');
const data = await response.json();
```

## Important Notes

<callout icon="⚠️" color="yellow">
	- Note 1: Make sure to authenticate first
	- Note 2: Rate limits apply to all endpoints
</callout>

---

## Further Reading

<details>
<summary>Advanced configuration options</summary>
	Detailed configuration guide coming soon.
</details>
```

---

## Example 4: Adding visual hierarchy to a meeting notes page

**Before:**
```
Meeting Notes 2026-06-29
Attendees: Alice, Bob
- Discussed project timeline
- Action item: Alice will send report
- Action item: Bob will review design
- Next meeting scheduled for next week
```

**After:**
```
# Meeting Notes — 2026-06-29

<callout icon="👥" color="gray">
**Attendees:** Alice, Bob
</callout>

---

## Agenda

- Project timeline review
- Action items
- Next steps

## Discussion

### Project Timeline

Discussed the current project timeline and identified key milestones.

## Action Items

- [ ] Alice — Send report
- [ ] Bob — Review design

---

<callout icon="📅" color="green">
**Next meeting:** Scheduled for next week
</callout>
```

---

## Example 5: Formatting a data reference page

**Before:**
```
Data Dictionary
Field1: Name
Field2: Age
Field3: Email
Field4: Status
```

**After:**
```
# Data Dictionary

Reference for all data fields used across the system.

---

| Field | Type | Description |
|-------|------|-------------|
| Name | String | Full name of the user |
| Age | Integer | User's age in years |
| Email | String | Contact email address |
| Status | Enum | Active, Inactive, Pending |

---

## Field Details

<details>
<summary>Status values</summary>
	- **Active**: User is active and can log in
	- **Inactive**: User account is disabled
	- **Pending**: Awaiting email verification
</details>
```
