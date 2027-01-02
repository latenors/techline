# Techline

Give your AI assistant a library of Markdown examples. Turn a rough brief into a readable Obsidian note with tables, cards and diagrams.

[**Install Techline**](https://community.obsidian.md/themes/techline) · [Style template](https://raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md) · [Optional Techhub plugin](https://community.obsidian.md/plugins/techhub) · [Setup](#installation)

![Techline · A release note](screenshots/guide-cover.png)

**1.8.2** &nbsp; / &nbsp; Obsidian 1.6.0+ &nbsp; / &nbsp; Desktop and mobile &nbsp; / &nbsp; Light and dark &nbsp; / &nbsp; MIT or Apache-2.0

## From a brief to a working note

A launch brief might contain ten tasks, three deadlines and one unresolved question. Ask an assistant to group the tasks by stage, put dates in a table and leave the question open. Techline styles the result using system fonts and bundled icons. You can still read and edit the Markdown without a plugin.

![Markdown source beside the same short release checklist](screenshots/guide-compare.png)

## Two prompts to send to your AI assistant

[**Download Showcase.md**](https://raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md) · [Complete AI kit](examples/Techline-AI-Kit.zip) · [View Markdown source](https://github.com/latenors/techline/blob/main/examples/Showcase.md?plain=1)

Attach **Showcase.md** to a conversation in **Codex, Grok, Claude, Muse** or another AI assistant. Tell it whether Techhub is enabled. Copy **one** Markdown prompt below and send it with your request.

The template covers **11 categories and 49 examples**. Open it in Reading view to browse, or switch to Source mode to copy a block.

![Attach the reference, describe the task and review the result](screenshots/guide-workflow.png)

### Prompt 1 · Set the default style

Save this prompt in your AI project instructions. Keep the template available for every new or edited note.

```markdown
# Standing instructions for Obsidian
- Read the complete `Showcase.md` before editing. If unavailable, request it and wait.
- For every future note you create or edit, use only matching examples from this template. Follow their Markdown structure, syntax, spacing and nesting exactly.
- Preserve the source content and language. Never copy sample data or invent styles. Use Techhub blocks only when enabled.
```

### Prompt 2 · Restyle the current note

Send this prompt to an assistant with access to the active note and permission to create a backup. It must verify the backup before editing.

```markdown
# Reformat the active Obsidian note
1. Read the complete `Showcase.md` and identify the active note. Stop if either is unavailable.
2. Before editing, save a separate timestamped copy of the original note. Verify it byte for byte. If verification fails or backup is unavailable, stop without editing.
3. Reorganize the note for clarity using only matching template examples. Follow their exact Markdown syntax and nesting. Preserve all content, properties, links, anchors, embeds, code, task states and saved answers.
4. Verify the result against the original and report the backup path.
```

[Both Markdown prompts](examples/AI-Prompts.md) · [AI writing guide](examples/AI-Guide.md) · [Component reference](examples/Component-Reference.md)

**Try a complete note** · [Project dashboard](examples/Project-Dashboard.md) · [Runbook](examples/Technical-Documentation.md) · [Data report](examples/Data-Report.md) · [Meeting notes](examples/Meeting-Notes.md) · [Decision record](examples/Decision-Record.md) · [Weekly review](examples/Weekly-review.md)

The kit contains ten Markdown files. Extract them together to keep local links working. Only share material you are comfortable sending to your chosen assistant. Neither project calls an AI service.

## Light and dark

![The same table and nested quote switching between light and dark](screenshots/guide-modes.gif)

[Side by side](screenshots/guide-modes.png) · [Light detail](screenshots/guide-light.png) · [Dark detail](screenshots/guide-dark.png)

The same total, quote and nested response in both modes. Switch appearance in Obsidian without changing the note. Use the detail links for a closer look.

## Explore all 49 examples

**Native** uses Obsidian and Techline. **Enhanced** adds optional Techhub controls to readable Markdown. **Techhub** blocks display their source until the plugin is enabled. The gallery mixes interface captures with layout illustrations. Open the linked examples for the exact syntax.

[01 Tables](#tables) · [02 Text and links](#text-and-links) · [03 Lists and directories](#lists-and-directories) · [04 Cards and boards](#cards-and-boards) · [05 Tasks and progress](#tasks-and-progress) · [06 Interaction and decisions](#interaction-and-decisions) · [07 Callouts and folding](#callouts-and-folding) · [08 Code and math](#code-and-math) · [09 Mind maps and diagrams](#mind-maps-and-diagrams) · [10 Data and charts](#data-and-charts) · [11 Quotes and footnotes](#quotes-and-footnotes)

## Tables

Start with a schedule or a comparison. For an invoice, leave a blank quoted line before the total in `[!table-footer]`. This creates a visual footer while keeping the data in a standard Markdown table. Techhub adds result icons and the cohort report.

![Tables](screenshots/guide-tables.png)

[Inbox](examples/Showcase.md#inbox) · [Project status](examples/Showcase.md#project-status) · [Table with footer](examples/Showcase.md#table-with-footer) · [Date ranges](examples/Showcase.md#date-ranges) · [Schedule](examples/Showcase.md#schedule) · [Feature comparison](examples/Showcase.md#feature-comparison) · [Status markers](examples/Showcase.md#status-markers) · [Note cohorts](examples/Showcase.md#note-cohorts)

<details>
<summary>View Markdown · Table with footer</summary>

````markdown
> [!table-footer]
> | Item | Size | Qty | Unit price | Amount |
> | --- | --- | --- | --- | --- |
> | Notebook | A5 | 3 | $12 | $36 |
> | Pen | 0.5 mm | 5 | $4 | $20 |
> | Folder | A4 | 2 | $8 | $16 |
>
> Total $72, including tax.
````

</details>

## Text and links

Use headings to separate the argument from its evidence. Highlight one deadline, format identifiers as code and link back to a specific heading. Techhub can color repeated tag outlines consistently.

![Text and links](screenshots/guide-text.png)

[Heading levels](examples/Showcase.md#heading-levels) · [Body text](examples/Showcase.md#body-text) · [Emphasis](examples/Showcase.md#emphasis) · [Internal links](examples/Showcase.md#internal-links) · [External links](examples/Showcase.md#external-links) · [Tags](examples/Showcase.md#tags) · [Divider](examples/Showcase.md#divider)

<details>
<summary>View Markdown · Emphasis</summary>

````markdown
**Bold** · *Italic* · ***Bold italic*** · ~~Canceled~~ · ==Highlight== · `Inline code`
````

</details>

## Lists and directories

A hard line break keeps a detail with its parent item. Use flat ordered lists for priorities. With Techhub, drag a handle or press Option + Up or Down to reorder. End a folder label with a slash and nest internal links for a collapsible tree.

![Lists and directories](screenshots/guide-lists.png)

[Unordered list](examples/Showcase.md#unordered-list) · [Ordered list](examples/Showcase.md#ordered-list) · [File tree](examples/Showcase.md#file-tree) · [Directory tree](examples/Showcase.md#directory-tree)

<details>
<summary>View Markdown · Unordered list</summary>

````markdown
- **Maya** updated the home page *09:42*\
  Design · Adjusted heading and card spacing
- **Jonas** published a preview *10:16*\
  Development · Added a narrow layout
- **Lin** finished the first review *11:30*\
  Testing · Passed 12 checks
- **Maya** summarized the feedback *14:05*\
  Documentation · Added handoff notes
````

</details>

## Cards and boards

Use equal cards for independent topics. To group tasks by status, nest `todo`, `info` and `success` inside an `example` callout. Moving the task line changes its column.

![Cards and boards](screenshots/guide-cards.png)

[Image cards](examples/Showcase.md#image-cards) · [Text cards](examples/Showcase.md#text-cards) · [Sprint board](examples/Showcase.md#sprint-board)

<details>
<summary>View Markdown · Sprint board</summary>

````markdown
> [!example] Sprint 24
> > [!todo] To do
> > - [ ] Organize icons
> > - [ ] Update documentation
>
> > [!info] In progress
> > - [ ] Proofread copy
>
> > [!success] Done
> > - [x] Adjust letter spacing
````

</details>

## Tasks and progress

Use checkboxes for actions and bold the current stage. Techline styles 24 built-in status tags such as #Queued, #Active and #Blocked. With Techhub, a dated progress table becomes a filterable timeline.

![Tasks and progress](screenshots/guide-tasks.png)

[Task list](examples/Showcase.md#task-list) · [Multiple stages](examples/Showcase.md#multiple-stages) · [Work and deployment](examples/Showcase.md#work-and-deployment) · [Timeline](examples/Showcase.md#timeline)

<details>
<summary>View Markdown · Multiple stages</summary>

````markdown
> [!stages] Page review
> 1. Prepare
> 2. **Verify**
> 3. Review
> 4. Archive
````

</details>

## Interaction and decisions

Keep a reusable prompt separate from the material it acts on. Techhub adds speaker previews, single-choice questions and manual checklists. Saving a form changes that block in the note.

![Interaction and decisions](screenshots/guide-forms.png)

[Prompt template](examples/Showcase.md#prompt-template) · [Conversation](examples/Showcase.md#conversation) · [Decision form](examples/Showcase.md#decision-form) · [Manual checklist](examples/Showcase.md#manual-checklist)

<details>
<summary>View Markdown · Prompt template</summary>

````markdown
> [!example|prompt] Document summary
> Summarize the material below. List the key findings, open questions and evidence for each.
>
> **Source** · Paste the original text here.
````

</details>

## Callouts and folding

Use an expanded tip for the step everyone needs and a collapsed question for an exception. Folding works in Obsidian. Techhub previews additional variants and copies their source.

![Callouts and folding](screenshots/guide-callouts.png)

[Frequently asked questions](examples/Showcase.md#frequently-asked-questions)

<details>
<summary>View Markdown · Frequently asked questions</summary>

````markdown
> [!question]- How do I reuse an example?
> Copy its Markdown in Source mode and paste it into another note.

Pick a question and click the title to toggle its answer. `[!question]+` starts open and `[!question]-` starts closed.

```techline-preview
faq
```
````

</details>

## Code and math

Use a language fence for code, a text fence for literal spacing and dollar signs for math. Keep commands and units unchanged when you ask AI to restructure a technical note.

![Code and math](screenshots/guide-code.png)

[JSON](examples/Showcase.md#json) · [JavaScript](examples/Showcase.md#javascript) · [Plain text](examples/Showcase.md#plain-text) · [Inline math](examples/Showcase.md#inline-math) · [Display math](examples/Showcase.md#display-math)

<details>
<summary>View Markdown · Display math</summary>

````markdown
$$
P = \frac{18}{24} \times 100\% = 75\%
$$
````

</details>

## Mind maps and diagrams

Use Mermaid for a sequence or branching process. Give parallel tasks a shared destination. Name both participants in a handoff so the reader can follow each reply.

![Mind maps and diagrams](screenshots/guide-maps.png)

[Branch and merge](examples/Showcase.md#branch-and-merge) · [Flowchart](examples/Showcase.md#flowchart) · [Sequence diagram](examples/Showcase.md#sequence-diagram)

<details>
<summary>View Markdown · Sequence diagram</summary>

````markdown
```mermaid
sequenceDiagram
    participant A as Design
    participant B as Development
    A->>B: Send design files
    B-->>A: Return a preview
```
````

</details>

## Data and charts

Start with the source numbers. Native Mermaid supports pies. Techhub adds selectable legends, period comparisons, funnels and local activity widgets. Market values come from your table. The solid line shows the current series and the dashed line shows the previous one.

![Illustration of October expenses and closing prices](screenshots/guide-data.png)

[Folder rankings](examples/Showcase.md#folder-rankings) · [Activity bars](examples/Showcase.md#activity-bars) · [Summary statistics](examples/Showcase.md#summary-statistics) · [Conversion funnel](examples/Showcase.md#conversion-funnel) · [Pie chart](examples/Showcase.md#pie-chart) · [Market and trends](examples/Showcase.md#market-and-trends)

<details>
<summary>View Markdown · Pie chart</summary>

````markdown
```mermaid
pie title October expenses (CNY)
    "Housing" : 1250
    "Food" : 486
    "Shopping" : 398
    "Travel" : 313
    "Entertainment" : 214
    "Subscriptions" : 87
```
````

</details>

## Quotes and footnotes

Keep a review comment inside the original quote. For repeated text, embed a block by ID. Use footnotes for attribution and give each citation a unique definition.

![Quotes and footnotes](screenshots/guide-quotes.png)

[Quote](examples/Showcase.md#quote) · [Nested quote](examples/Showcase.md#nested-quote) · [Block embed](examples/Showcase.md#block-embed) · [Footnote](examples/Showcase.md#footnote)

<details>
<summary>View Markdown · Nested quote</summary>

````markdown
> Review notes
> > Make the title easy to distinguish from the summary.
````

</details>

## On smaller screens

![Narrow layouts](screenshots/guide-phones.png)

[List detail](screenshots/guide-phone.png) · [Chart detail](screenshots/guide-phone2.png)

Keep the first column short on a phone. Use a list for sequential updates and reserve tables for comparisons. These narrow layouts illustrate the same content at phone width.

## Installation

Requires **Obsidian 1.6.0 or later** on desktop or mobile. Techline works independently, with system fonts and embedded icons.

### Community themes

1. Open **Settings → Appearance → Themes → Manage**.
2. Search for **Techline** by Weylan.
3. Select **Install and use**.

### Manual installation

1. Download [Techline.zip](https://github.com/latenors/techline/releases/latest/download/Techline.zip) and extract the Techline folder into `.obsidian/themes/`.
2. Check that `.obsidian/themes/Techline/` contains `manifest.json` and `theme.css`. You can also download these two files from the same [release](https://github.com/latenors/techline/releases/latest).
3. Select **Techline** in **Settings → Appearance**.

### Set up your first note

- **Template** · Save [Showcase.md](https://raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md) in your vault separately. Open it in Reading view to explore layouts, including table footers and dark mode.
- **Interactive examples** · Install and enable [Techhub](https://community.obsidian.md/plugins/techhub) separately for charts, list sorting and decision forms. See the [manual setup](https://github.com/latenors/techhub#install). Existing `techline`, `techline-confirm` and `techline-preview` blocks still work.
- **Appearance** · The optional Style Settings plugin adjusts line height, reading width, title and file tree sizes, callout icons, table density, list markers and card shadows.

## Questions

### Can I use this without AI?

Yes. Copy examples in Source mode, or write standard Markdown yourself.

### Why do I see a code block?

Check the fence name, open Reading view and enable Techhub if the example needs it. For theme-only notes, use the native alternatives in the [guide](examples/AI-Guide.md).

### Will updating the theme replace my notes?

The theme files and your copied notes live separately. Download a new template separately when you want the latest examples.

[Changes](CHANGELOG.md) · [Report a problem](https://github.com/latenors/techline/issues) · [Contributing](CONTRIBUTING.md)

## Credits and licenses

- [Hugeicons Free](https://hugeicons.com/) — MIT, © 2025 Hugeicons.
- Design references include [Kokonut UI](https://kokonutui.pro/), [Minimal](https://github.com/kepano/obsidian-minimal) and [Things](https://github.com/colineckert/obsidian-things).

[Original work by Weylan](NOTICE) is available under [MIT](LICENSES/MIT.txt) or [Apache-2.0](LICENSES/Apache-2.0.txt). [Third-party notices](theme.css#L1) are included in the stylesheet.
