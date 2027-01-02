# Component reference

[Showcase](Showcase.md) · [Writing guide](AI-Guide.md) · [Prompts](AI-Prompts.md)

Native means Obsidian with Techline. Native + Techhub keeps readable source when the extra controls are unavailable. Techhub indicates a plugin block. The heading links open the complete example.

Jump to [Tables](#tables) · [Text and links](#text-and-links) · [Lists and directories](#lists-and-directories) · [Cards and boards](#cards-and-boards) · [Tasks and progress](#tasks-and-progress) · [Interaction and decisions](#interaction-and-decisions) · [Callouts and folding](#callouts-and-folding) · [Code and math](#code-and-math) · [Mind maps and diagrams](#mind-maps-and-diagrams) · [Data and charts](#data-and-charts) · [Quotes and footnotes](#quotes-and-footnotes)

## Tables

### 01 · [Inbox](Showcase.md#inbox)

**Native** · Route new requests by category. Keep an item, owner and time on the same row.

````markdown
| Sender | Category | Subject | Time |
| --- | --- | --- | ---: |
| Stripe | ==Billing== | Your invoice for October is ready | 9:41 AM |
| Maya Chen | `Product` | Re: Pricing page copy, last pass | 9:12 AM |
| Vercel | ==Deploy== | Deployment failed on main | 8:55 AM |
| Linear | `Tasks` | 3 issues were assigned to you this week | Yesterday |
| Jonas Weber | ==Contracts== | Contract for the Q4 retainer, signed | Yesterday |
| GitHub | `Code` | Pull request #48 was merged | Oct 14 |
| Calendar | ==Meeting== | Design review starts at 10:00 | Oct 13 |
| Workspace | `Security` | New sign-in on your account | Oct 12 |
````

### 02 · [Project status](Showcase.md#project-status)

**Native** · Compare ongoing projects. Keep dates and state in separate columns.

````markdown
| Project | Status | Owner | Time |
| --- | --- | --- | ---: |
| Type and color | Done | Maya | 09:41 |
| Component styles | In progress | Jonas | 10:20 |
| Interaction tests | Pending | Lin | 14:30 |
````

### 03 · [Table with footer](Showcase.md#table-with-footer)

**Native** · Summarize a purchase. Quote every table line and leave a quoted blank line before the final paragraph. The footer spans visually.

The last paragraph spans the full width of the table. Leave a blank quoted line between the last item and the footer.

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

### 04 · [Date ranges](Showcase.md#date-ranges)

**Native** · Compare project windows. Keep both dates in ISO order.

````markdown
| Stage | Start date | End date |
| --- | --- | --- |
| Design | 2026-12-14 | 2026-12-18 |
| Review | 2026-12-21 | 2026-12-25 |
````

### 05 · [Schedule](Showcase.md#schedule)

**Native** · Plan a day. Put time first and include a location or meeting link.

````markdown
| Time | Task | Location |
| --- | --- | --- |
| 09:30 | Design review | Room A |
| 14:00 | Interaction tests | Techhub |
````

### 06 · [Feature comparison](Showcase.md#feature-comparison)

**Native + Techhub** · Compare tiers. Center result columns and use ✓, X or —. Techhub adds icons to supported results.

**Techhub** replaces the comparison symbols with icons.

````markdown
| Feature | Basic | Pro |
| --- | :---: | :---: |
| Local notes | ✓ | ✓ |
| Team collaboration | — | ✓ |
| Custom permissions | X | ✓ |

✓ Supported · X Unsupported · — Not applicable
````

### 07 · [Status markers](Showcase.md#status-markers)

**Native** · Show a short status in a cell. Use highlight for completion, inline code for review and plain text for pending work.

````markdown
| Highlight | Inline code | Plain text |
| --- | --- | --- |
| ==Done== | `Awaiting review` | Not started |
````

### 08 · [Note cohorts](Showcase.md#note-cohorts)

**Techhub** · Group notes by creation month. A later edit is inferred from the last modification timestamp.

Groups notes in this vault by creation month.

````markdown
```techline
cohort-table
```
````

## Text and links

### 09 · [Heading levels](Showcase.md#heading-levels)

**Native** · Organize a long report. Use one H1 and consecutive heading levels. The sample illustrates all six levels.

````markdown
<h1>Heading 1 · Techhub</h1>
<h2>Heading 2 · Workspace</h2>
<h3>Heading 3 · Components</h3>
<h4>Heading 4 · Details</h4>
<h5>Heading 5 · Notes</h5>
<h6>Heading 6 · Caption</h6>
````

### 10 · [Body text](Showcase.md#body-text)

**Native** · Write a readable update. Start a new paragraph for a new idea.

````markdown
We finished the home page layout today. The next review is on Friday. System font · 0123456789
````

### 11 · [Emphasis](Showcase.md#emphasis)

**Native** · Draw attention to one phrase. Balance paired markers and reserve inline code for literals.

````markdown
**Bold** · *Italic* · ***Bold italic*** · ~~Canceled~~ · ==Highlight== · `Inline code`
````

### 12 · [Internal links](Showcase.md#internal-links)

**Native** · Navigate within a note. Replace every sample heading target with a heading that exists.

````markdown
[[#Image cards|Image cards]] · [[#Task list|Task list]] · [[#Project status|Jump to project status]]
````

### 13 · [External links](Showcase.md#external-links)

**Native** · Credit an external source. Use a descriptive label and keep the original URL.

````markdown
[Techline](https://github.com/latenors/techline) · [Obsidian](https://obsidian.md/)
````

### 14 · [Tags](Showcase.md#tags)

**Native + Techhub** · Group related topics. Keep nested tag segments together with a slash.

**Techhub** adds colors to tag outlines.

````markdown
#Design #Project/Review #Techline
````

### 15 · [Divider](Showcase.md#divider)

**Native** · Separate two phases. Leave blank lines around a horizontal rule.

````markdown
---
````

## Lists and directories

### 16 · [Unordered list](Showcase.md#unordered-list)

**Native + Techhub** · Record updates. Use a trailing backslash and an indented second line for detail.

**Techhub** selects icons based on each entry.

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

### 17 · [Ordered list](Showcase.md#ordered-list)

**Native + Techhub** · Prioritize work. Keep the list flat and place continuation lines under their item.

**Techhub** adds handles for reordering the actual list.

````markdown
1. **Check search ranking** *Tomorrow*\
   APP-397 · Search
2. **Add company details to invoices** *Wednesday*\
   FIN-405 · Billing
3. **Fix checkout alignment** *Today*\
   UI-412 · Checkout
4. **Check the mobile menu** *Friday*\
   UI-418 · Navigation
````

### 18 · [File tree](Showcase.md#file-tree)

**Native + Techhub** · Browse related notes. End folder labels with a slash and use nested internal links for leaves.

**Techhub** adds folder controls. These file names link to sections in this note.

````markdown
- Workspace/
  - Projects/
    - Website/
      - Specs/
        - [[#Image cards|Design.md]]
        - [[#Task list|Design-Client.md]]
        - [[#Work and deployment|Design-Server.md]]
        - [[#Feature comparison|Requirements.md]]
  - Templates/
    - [[#Contents|index.md]]
````

### 19 · [Directory tree](Showcase.md#directory-tree)

**Native** · Explain a directory structure without clickable links. Preserve whitespace in the text fence.

````markdown
```text
Workspace/
├── Projects/
│   └── Website/
│       └── Specs/
│           ├── Design.md
│           ├── Design-Client.md
│           ├── Design-Server.md
│           └── Requirements.md
└── Templates/
    └── index.md
```
````

## Cards and boards

### 20 · [Image cards](Showcase.md#image-cards)

**Native** · Present a small collection. Use the illustrated card variants and preserve the two quote levels.

````markdown
> [!cards]
> > [!card|app] Tidepool app
> > Mobile health app
>
> > [!card|brand] Halden rebrand
> > Brand identity and colors
>
> > [!card|icons] Fieldnotes icons
> > Icons and visual guidelines
````

### 21 · [Text cards](Showcase.md#text-cards)

**Native** · Compare roles. Keep each nested card short and use its title as the role.

````markdown
> [!cards]
> > [!card] Design
> > Set type, spacing and colors.
>
> > [!card] Development
> > Write in Markdown syntax.
>
> > [!card] Review
> > Test wide and narrow layouts.
````

### 22 · [Sprint board](Showcase.md#sprint-board)

**Native** · Track a sprint. Nest task lists under the To do, In progress and Done callouts.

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

## Tasks and progress

### 23 · [Task list](Showcase.md#task-list)

**Native + Techhub** · List actions. Keep unchecked tasks open until a person confirms completion.

**Techhub** adds counts and a status picker.

````markdown
- [x] **Create a workspace**
- [ ] **Check the layout** #Active
- [ ] **Confirm delivery** #Queued
````

### 24 · [Multiple stages](Showcase.md#multiple-stages)

**Native + Techhub** · Track a sequence. Bold the current stage and use the documented done or blocked metadata only when warranted.

**Techhub** adds a stage picker.

````markdown
> [!stages] Page review
> 1. Prepare
> 2. **Verify**
> 3. Review
> 4. Archive
````

### 25 · [Work and deployment](Showcase.md#work-and-deployment)

**Native + Techhub** · Explore a deployment. Preserve Date, Stage, Task, Status, Owner and Notes in that order.

**Techhub** turns this table into a filterable timeline.

````markdown
> [!progress] Release plan · Deployment progress
>
> | Date | Stage | Task | Status | Owner | Notes |
> | --- | --- | --- | --- | --- | --- |
> | 2026-10-08 09:00 | Planning | Agree on scope | Done | Maya | Define acceptance criteria |
> | 2026-10-09 10:30 | Planning | Schedule the release | Done | Jonas | Confirm on-call coverage |
> | 2026-10-10 14:00 | Build | Finish the page | Done | Lin | Desktop layout |
> | 2026-10-10 16:30 | Build | Adapt for mobile | Done | Maya | Narrow layout |
> | 2026-10-12 10:00 | Build | Test API integration | Done | Lin | First round passed |
> | 2026-10-14 09:00 | Deploy | Deploy to staging | Done | Jonas | Version 1.2 |
> | 2026-10-15 13:30 | Deploy | Test rollback | Done | Jonas | Recovery succeeded |
> | 2026-10-16 14:30 | Review | Review permissions | Done | Maya | Access list checked |
> | 2026-10-18 11:30 | Deploy | Roll out in batches | In progress | Jonas | First 10% |
> | 2026-10-18 15:10 | Deploy | Inspect logs | In progress | Lin | Track the error rate |
> | 2026-10-19 09:30 | Review | Retest sign-in | Blocked | Maya | Waiting for a test account |
> | 2026-10-21 16:00 | Review | Confirm delivery | Not started | Maya | Complete the review record |
````

### 26 · [Timeline](Showcase.md#timeline)

**Native** · Reconstruct a history. Preserve the actual order and timestamps of events.

````markdown
> [!abstract] Release history
> 1. **Monday** · Choose fonts and colors
> 2. **Wednesday** · Finish the desktop layout
> 3. **Friday** · Publish the theme
````

## Interaction and decisions

### 27 · [Prompt template](Showcase.md#prompt-template)

**Native** · Save reusable instructions. Separate the request from its source material.

````markdown
> [!example|prompt] Document summary
> Summarize the material below. List the key findings, open questions and evidence for each.
>
> **Source** · Paste the original text here.
````

### 28 · [Conversation](Showcase.md#conversation)

**Techhub** · Explore speaker layouts. Use the dialogue preview and copy the resulting example before personalizing it.

````markdown
Switch speakers and message types. Copy the exchange and replace the names and messages.

```techline-preview
dialogue
```
````

### 29 · [Decision form](Showcase.md#decision-form)

**Techhub** · Record one choice. Each option needs a title. Remove the entire result object when creating a new question.

This saved example can be edited. Confirming writes to this note.

````markdown
```techline-confirm
{
  "context": "Techline  /  Release plan  /  01",
  "question": "What should this release include?",
  "detail": "The theme works independently. Including Techhub changes the test scope and schedule.",
  "options": [
    {
      "title": "Theme only",
      "detail": "Ship the layout and colors now. Add interactive tools after testing the plugin.",
      "recommended": true
    },
    {
      "title": "Release the theme and Techhub together",
      "detail": "Deliver both packages after compatibility testing."
    }
  ],
  "result": {
    "choice": 1,
    "selected": "Release the theme and Techhub together",
    "note": "",
    "confirmedAt": "2026-12-29T14:33:51.245Z"
  }
}
```
````

### 30 · [Manual checklist](Showcase.md#manual-checklist)

**Techhub** · Record several steps. Keep manual mode and omit completed indices until the user saves progress.

Saving updates the checklist in this note.

````markdown
```techline-confirm
{
  "mode": "manual",
  "question": "Preflight checklist",
  "detail": "Check each item after completing it.",
  "options": [
    {
      "title": "Prepare the workspace",
      "detail": "Back up the current theme and plugin settings and record their versions."
    },
    {
      "title": "Review the layout",
      "detail": "Test tables, cards and tasks in light and dark modes."
    },
    {
      "title": "Verify interactions",
      "detail": "Save a choice and a note in a test file. Reopen it to verify both."
    },
    {
      "title": "Summarize findings",
      "detail": "Record open issues, reproduction steps and the release decision."
    }
  ]
}
```
````

## Callouts and folding

Use a plus sign for an expanded tip and a minus sign for a collapsed question. The optional picker produces Markdown you can copy.

````markdown
> [!tip]+ Reuse a layout
> Copy the entire block, including its quote markers.

```techline-preview
callouts
```
````

### 31 · [Frequently asked questions](Showcase.md#frequently-asked-questions)

**Native + Techhub** · Collect common questions. Start closed with a minus sign and use a plus sign for expanded answers.

**Techhub** adds a question picker.

````markdown
> [!question]- How do I reuse an example?
> Copy its Markdown in Source mode and paste it into another note.

Pick a question and click the title to toggle its answer. `[!question]+` starts open and `[!question]-` starts closed.

```techline-preview
faq
```
````

## Code and math

### 32 · [JSON](Showcase.md#json)

**Native** · Share configuration. Use valid JSON without trailing commas or comments.

````markdown
```json
{
  "theme": "Techline",
  "light": true,
  "radius": 16
}
```
````

### 33 · [JavaScript](Showcase.md#javascript)

**Native** · Document behavior. Keep source code literal and identify the language.

````markdown
```javascript
const title = "Techhub"
console.log(title)
```
````

### 34 · [Plain text](Showcase.md#plain-text)

**Native** · Show literal spacing. Use a text fence when syntax highlighting would distract.

````markdown
```text
Templates/
├── Design.md
├── Project.md
└── index.md
```
````

### 35 · [Inline math](Showcase.md#inline-math)

**Native** · Explain a relationship within a sentence. Pair single dollar signs.

````markdown
The area of a rectangle is $A = w \times h$.
````

### 36 · [Display math](Showcase.md#display-math)

**Native** · Show a calculation separately. Place double dollar signs on their own lines.

````markdown
$$
P = \frac{18}{24} \times 100\% = 75\%
$$
````

## Mind maps and diagrams

### 37 · [Branch and merge](Showcase.md#branch-and-merge)

**Native** · Show parallel work. Preserve the map wrapper, graph direction and shared destination.

````markdown
> [!map] support-triage · Run #4821 *Completed · 5.30s*
> ```mermaid
> flowchart LR
>   A["`New support ticket
> T–20931 · webhook`"]:::trigger
>   B["`Plan the response
> 3 tool calls · 1.2s`"]:::model
>   C["`Search docs
> 4 passages · 312ms`"]:::docs
>   D["`Query CRM
> 12 rows · 84ms`"]:::database
>   E["`List charges
> 2 charges · 640ms`"]:::charges
>   F["`Draft reply
> Refund queued · 0.8s`"]:::output
>   A --- B
>   B --- C & D & E
>   C & D & E --- F
> ```
````

### 38 · [Flowchart](Showcase.md#flowchart)

**Native** · Explain a process. Give each node a unique ID and connect the steps explicitly.

````markdown
```mermaid
flowchart LR
  A[Design] --> B[Development] --> C[Verify]
  C --> D[Archive]
```
````

### 39 · [Sequence diagram](Showcase.md#sequence-diagram)

**Native** · Explain a handoff. Declare participants before messages and distinguish replies.

````markdown
```mermaid
sequenceDiagram
    participant A as Design
    participant B as Development
    A->>B: Send design files
    B-->>A: Return a preview
```
````

## Data and charts

### 40 · [Folder rankings](Showcase.md#folder-rankings)

**Techhub** · Rank folders by note count. This uses the current vault, not the fictional project.

Ranks folders by note count in this vault.

````markdown
```techline
leaderboard
```
````

### 41 · [Activity bars](Showcase.md#activity-bars)

**Techhub** · Explore recent edits. Each file contributes its latest edit once, regardless of edit frequency.

Counts each note once by its last edit.

````markdown
```techline
streak-peek-card
```
````

### 42 · [Summary statistics](Showcase.md#summary-statistics)

**Native + Techhub** · Compare measures. Keep the dimensions and units from the source table.

**Techhub** plots the series below the table.

````markdown
> [!stats] Service overview · Last 30 days
>
> | Metric | Current | Change |
> | --- | ---: | ---: |
> | Runs | 196M | +11.4% |
> | Startup time P95 | 124 ms | −18.6% |
> | Success rate | 99.95% | +0.04% |
> | Active teams | 2,412 | +7.9% |
>
> 38 42 41 45 44 48 52 54 49 52 56 58 55 61 58 64 63 66 65 70 68 73 76 74 81 83 80 87 88 91
````

### 43 · [Conversion funnel](Showcase.md#conversion-funnel)

**Native + Techhub** · Show conversion between stages. Keep counts nonnegative and the initial count positive.

**Techhub** adds a funnel with segment filters.

````markdown
> [!funnel] Signup funnel · Last 30 days
>
> | Stage | All | Desktop | Mobile |
> | --- | ---: | ---: | ---: |
> | Signup | 12480 | 7600 | 4880 |
> | Verify | 9984 | 6200 | 3784 |
> | Activation | 7090 | 4410 | 2680 |
> | Trial | 3300 | 2100 | 1200 |
> | Paid | 1830 | 1200 | 630 |
>
> | Why users left after activation | People |
> | --- | ---: |
> | Stayed on the free plan | 2085 |
> | Reached import limits | 1137 |
> | Did not invite teammates | 568 |
````

### 44 · [Pie chart](Showcase.md#pie-chart)

**Native + Techhub** · Show a breakdown. Use quoted category names and positive numeric values.

**Techhub** adds an interactive legend.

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

### 45 · [Market and trends](Showcase.md#market-and-trends)

**Native + Techhub** · Compare periods. Keep series ordered, preserve units and use matched time intervals.

**Techhub** plots each series and compares periods.

````markdown
> [!market] Market trends · Sample data
>
> | Category | Metric | Unit | Period | Start | End | Current series | Previous series | Stocks | Bonds | Cash |
> | --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
> | Stocks | Sample stock · Closing price | CNY | 10 trading days | 06/03 | 06/14 | 132.40 134.10 133.30 136.80 135.20 137.70 137.10 140.20 139.60 142.35 | 131.80 133.40 131.50 130.70 132.60 131.20 133.80 134.50 133.90 135.40 | | | |
> | Economy | Consumer price index · Annual change | % | Six months | Jan | Jun | 1.2 1.5 1.3 1.8 2.0 1.9 | 0.8 1.0 1.1 0.9 1.4 1.6 | | | |
> | News | International trade · Daily coverage | articles | Last 7 days | 06/08 | 06/14 | 86 104 92 137 172 151 125 | 70 82 117 90 103 86 98 | | | |
> | Currencies | USD to CNY · Exchange rate | | Last 7 days | 06/08 | 06/14 | 7.2530 7.2485 7.2571 7.2490 7.2403 7.2427 7.2360 | 7.2458 7.2543 7.2501 7.2630 7.2584 7.2513 7.2492 | | | |
> | Index | Composite index · Closing level | points | 10 trading days | 06/03 | 06/14 | 3251.60 3243.10 3286.50 3309.30 3291.00 3307.80 3332.70 3346.40 3322.80 3358.50 | 3228.10 3250.20 3242.70 3210.50 3225.60 3240.90 3222.30 3256.10 3249.00 3268.60 | | | |
> | Portfolio | Portfolio value | $ | 7D | 10/08 | 10/14 | 12130 12170 11880 11720 12340 12280 12212 | 12220 12200 11880 11940 12090 12380 12298 | 7948 | 3386 | 878 |
> | Portfolio | Portfolio value | $ | 30D | 09/15 | 10/14 | 11500 11770 11700 12020 11980 12190 12130 11720 12340 12212 | 11300 11810 11490 11420 11750 11620 11510 11770 11810 11700 | 7948 | 3386 | 878 |
> | Portfolio | Portfolio value | $ | 90D | 07/17 | 10/14 | 10800 11240 10980 11300 11670 11500 11770 11700 12020 11980 12190 12212 | 10700 10900 10500 11190 11010 10880 10900 11230 10800 10700 10910 11000 | 7948 | 3386 | 878 |
````

## Quotes and footnotes

### 46 · [Quote](Showcase.md#quote)

**Native** · Highlight a statement. Keep an attribution on its own quoted line.

````markdown
> Give each card ==one topic== so readers can see the main point.
>
> *Design review · Layout notes*
````

### 47 · [Nested quote](Showcase.md#nested-quote)

**Native** · Distinguish a reviewer response. Add one quote level for the reply.

````markdown
> Review notes
> > Make the title easy to distinguish from the summary.
````

### 48 · [Block embed](Showcase.md#block-embed)

**Native** · Reuse a sentence. Give the source a unique block ID and update both references together.

````markdown
This sentence is the source of the embed below. ^techhub-sample

![[#^techhub-sample]]
````

### 49 · [Footnote](Showcase.md#footnote)

**Native** · Document a claim. Keep the citation key and its definition together.

````markdown
The chart tables use sample figures.[^sample]

[^sample]: The activity and folder widgets use your vault. The funnel and market figures are fictional.
````
