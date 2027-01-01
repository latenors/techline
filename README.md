# Techline

A standalone Obsidian theme for light and dark mode. Build tables, boards and release plans with an AI-ready Markdown style template.

Track a release from its first checklist to deployment in one note. Use the theme on its own for Markdown layouts. Techline Studio adds interactive charts, list sorting and forms that save decisions in the note.

![Techline — task and deployment progress](screenshots/cover.png)

## Explore Techline

[**Download the Markdown style template**](https://raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md) · [Read the source](https://github.com/latenors/techline/blob/main/examples/Showcase.md?plain=1)

Save the linked file as `Showcase.md` anywhere in your vault. It is an optional sample note with 11 categories and 49 examples. Open Reading view to explore it or Source mode to copy a section. **Native** examples need only the theme. **Studio** examples use the optional plugin. Work on a copy when trying forms or list sorting.

For AI-assisted writing, attach the file or give your assistant the raw link above. If it cannot open links, upload the Markdown file. Share only the material needed for your task. Neither project sends your notes to an AI service.

> Read Showcase.md as a style reference. Create a Markdown note for [my task]. Use only the relevant examples and preserve their syntax. Prefer Native blocks unless I say Studio is enabled. Replace sample data with my content and omit saved form results. Return only the finished note.

## Contents

- [Installation](#installation)
- [Typography and tables](#typography-and-tables)
- [Lists and cards](#lists-and-cards)
- [Tasks and deployment](#tasks-and-deployment)
- [Decisions and callouts](#decisions-and-callouts)
- [Code and diagrams](#code-and-diagrams)
- [Data and charts](#data-and-charts)
- [Credits and licenses](#credits-and-licenses)

## Installation

**Community themes.** Open Settings → Appearance → Themes → Manage, search for Techline by Weylan and select Install and use. If the listing is unavailable, use the manual installation below.

**Manual installation.** Download [Techline.zip](https://github.com/latenors/techline/releases/latest/download/Techline.zip). Extract the `Techline` folder into `.obsidian/themes/` in your vault. Open Settings → Appearance and select Techline.

**Requirements.** Obsidian 1.6.0 or later. Techline uses system fonts and embeds its icons for offline use. Only `manifest.json` and `theme.css` are required. To install manually without the ZIP, copy both files from the same [release](https://github.com/latenors/techline/releases/latest) to `.obsidian/themes/Techline/`.

**Style template.** [Save the current sample note](https://raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md) separately. Community theme installation does not copy notes into your vault. For the new table footer and updated dark mode, use [theme.css](https://github.com/latenors/techline/raw/refs/heads/main/theme.css) and [manifest.json](https://github.com/latenors/techline/raw/refs/heads/main/manifest.json) from main together. These changes are not in the 1.8.0 release.

**[Techline Studio](https://github.com/latenors/techline-studio) is optional.** Installing the theme does not install or enable the plugin. Download [Techline Studio](https://github.com/latenors/techline/releases/download/1.8.0/techline-studio.zip) separately. Extract the `techline-studio` folder into `.obsidian/plugins/`, restart Obsidian and enable Techline Studio under Community plugins. Existing notes with the previous code block names remain supported. Open Reading view to use its interactive examples.

**Style Settings** lets you adjust line height, reading width, title and file tree sizes, callout icon size, table density, list markers and card shadows.

## Typography and tables

Six heading levels separate sections from examples. Inline code uses a monospace face. Text highlights have a pale yellow background. Standard tags have white backgrounds. Studio pairs each tag outline with its text color. Use internal links for note sections, block embeds for reusable passages and footnotes for citations.

Column headings are bold. Body cells use regular weight, including the first column. Highlight a category or wrap it in inline code to distinguish two categories. Dates and schedules use ordinary Markdown tables. Studio converts standalone ✓, X and — values to icons in comparison tables and State, Status or Result columns.

| Task | Category | Due |
| --- | --- | --- |
| Review the layout | ==Design== | Monday |
| Test navigation | `Development` | Tuesday |

Use `[!table-footer]` for a full-width note below a Markdown table. Keep a blank quoted line before the final paragraph. It looks like a single footer row and remains editable as text. Nested quotes use a lighter panel in dark mode.

<p align="center">
  <a href="screenshots/light.png"><img src="screenshots/light.png" alt="Light mode table footer and nested quote" width="46%"></a>
  <a href="screenshots/dark.png"><img src="screenshots/dark.png" alt="Dark mode table footer and nested quote" width="46%"></a>
</p>

<p align="center">
  <a href="screenshots/table.png"><img src="screenshots/table.png" alt="Category and project tables" width="480"></a>
</p>

## Lists and cards

List icons align with the first line. Use a hard line break for a second line of detail. In Studio, drag an ordered list item or use Option + Up or Down to reorder the source. On mobile, tap the handle to move an item one place. With Studio, folder names ending in a slash and nested links form a collapsible file tree.

<p align="center">
  <a href="screenshots/cards.png"><img src="screenshots/cards.png" alt="Image and text cards" width="560"></a>
</p>

Each card has its own border. The group has no frame. A three-column layout becomes a single column in narrow panes. Omit the metadata after `card` for a text-only card.

```markdown
> [!cards]
> > [!card|app] Mobile
> > Check touch targets and wrapping.
>
> > [!card] Desktop
> > Check keyboard navigation.
```

For a board, group `todo`, `info` and `success` callouts inside an `example` callout. Move the task line to change its column.

<details>
<summary>View the mobile layout for lists and nested quotes</summary>

<p align="center">
  <a href="screenshots/mobile.png"><img src="screenshots/mobile.png" alt="Lists and nested quotes at phone width" width="224"></a>
</p>

</details>

## Tasks and deployment

Use Markdown checkboxes for tasks. In Reading view, 24 built-in status tags such as `#Queued`, `#Active`, `#Blocked` and `#Done` appear as filled badges with white text. The original hashtag remains searchable. In an `[!stages]` callout, bold the current step. Use `|done` or `|blocked` for the overall state.

> [!stages] Website update
> 1. Plan
> 2. **Build**
> 3. Review
> 4. Deploy

Green marks completed work, purple marks the current step, red indicates a blocker and gray marks work that has yet to start. The manual checklist and deployment timeline share this palette.

Studio adds completion counts, interactive examples and a deployment timeline from a table inside `[!progress]`. Choose a 7-, 14- or 30-day window, or show all dates. Use the columns Date, Stage, Task, Status, Owner and Notes. Earlier column names still work. Without Studio, the table stays readable and the `techline-preview`, `techline-confirm` and `techline` blocks display their source.

<p align="center">
  <a href="screenshots/task-progress.png"><img src="screenshots/task-progress.png" alt="Task list, stage progress and timeline" width="460"></a>
</p>

## Decisions and callouts

In Studio, a `techline-confirm` block stores a question and an array of options. Choose one option, add requirements and confirm. Set `mode` to `manual` for a checklist. Saving records the selection and notes in the source block. Reopen the form to revise them.

Here is a manual checklist for a test note.

````markdown
```techline-confirm
{
  "mode": "manual",
  "question": "Ready to deploy?",
  "options": [
    {"title": "Review the desktop layout"},
    {"title": "Check navigation on a phone"}
  ]
}
```
````

Use `[!example|prompt]` for instructions and input material. The Studio dialogue preview switches speakers. Append `+` or `-` to a callout marker to start expanded or collapsed.

## Code and diagrams

Set the fence language to `json`, `javascript` or `text` for structured data, code or plain text. Use dollar signs for inline math and double dollar signs for display math. Branching workflows, flowcharts and sequence diagrams share black node outlines and a dotted canvas. The theme styles native Mermaid diagrams without Studio.

<p align="center">
  <a href="screenshots/map.png"><img src="screenshots/map.png" alt="Parallel workflow with a shared result" width="560"></a>
</p>

## Data and charts

Studio groups Markdown notes by folder, creation month or last modification date. A note counts once in the 7, 30 or 90 day view. The stats and funnel components read tables in the note. Select a chart segment to inspect its value and share.

<p align="center">
  <a href="screenshots/assets.png"><img src="screenshots/assets.png" alt="Distribution and market comparison" width="400"></a>
</p>

Teal and blue identify the primary data series. Warm accents distinguish additional categories. The market view compares two periods across stocks, economic indicators, event counts, exchange rates, indices and portfolios. The solid line represents the current series. The dashed line represents the previous series. Percentage metrics show changes in percentage points. Example values are simulated.

## Credits and licenses

- [Hugeicons Free](https://hugeicons.com/) — MIT, © 2025 Hugeicons.
- Design references include [Kokonut UI](https://kokonutui.pro/), [Minimal](https://github.com/kepano/obsidian-minimal) and [Things](https://github.com/colineckert/obsidian-things).

[Original work by Weylan](NOTICE) is available under [MIT](LICENSES/MIT.txt) or [Apache-2.0](LICENSES/Apache-2.0.txt). [Third-party notices](theme.css#L1) are included in the stylesheet.
