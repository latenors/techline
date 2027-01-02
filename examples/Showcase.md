---
type: Showcase
status: Active
author: Weylan
contents: "[[#Contents]]"
---
# Techline Showcase

[Techline theme](https://community.obsidian.md/themes/techline) · [Techhub plugin](https://community.obsidian.md/plugins/techhub)

Open this note in Reading view to explore the examples. Switch to Source mode to copy the Markdown. Keep a fresh copy if you plan to save form answers or reorder tasks.

**Native** · Obsidian and the Techline theme are enough.\
**Techhub** · Enable Techhub in Reading view. Without it, custom blocks show their source and chart tables stay readable.

**Using this file with AI** · Attach this complete reference (11 categories, 49 examples). Choose a standing style instruction or a backup-first reformat of the active note.

[Two Markdown prompts](https://github.com/latenors/techline/blob/main/examples/AI-Prompts.md) · [Component reference](https://github.com/latenors/techline/blob/main/examples/Component-Reference.md)

## Contents

- [[#Tables|Tables]]
- [[#Text and links|Text and links]]
- [[#Lists and directories|Lists and directories]]
- [[#Cards and boards|Cards and boards]]
- [[#Tasks and progress|Tasks and progress]]
- [[#Interaction and decisions|Interaction and decisions]]
- [[#Callouts and folding|Callouts and folding]]
- [[#Code and math|Code and math]]
- [[#Mind maps and diagrams|Mind maps and diagrams]]
- [[#Data and charts|Data and charts]]
- [[#Quotes and footnotes|Quotes and footnotes]]

## Tables

### Inbox

**Native**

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

### Project status

**Native**

| Project | Status | Owner | Time |
| --- | --- | --- | ---: |
| Type and color | Done | Maya | 09:41 |
| Component styles | In progress | Jonas | 10:20 |
| Interaction tests | Pending | Lin | 14:30 |

### Table with footer

**Native** · The last paragraph spans the full width of the table. Leave a blank quoted line between the last item and the footer.

> [!table-footer]
> | Item | Size | Qty | Unit price | Amount |
> | --- | --- | --- | --- | --- |
> | Notebook | A5 | 3 | $12 | $36 |
> | Pen | 0.5 mm | 5 | $4 | $20 |
> | Folder | A4 | 2 | $8 | $16 |
>
> Total $72, including tax.

### Date ranges

**Native**

| Stage | Start date | End date |
| --- | --- | --- |
| Design | 2026-12-14 | 2026-12-18 |
| Review | 2026-12-21 | 2026-12-25 |

### Schedule

**Native**

| Time | Task | Location |
| --- | --- | --- |
| 09:30 | Design review | Room A |
| 14:00 | Interaction tests | Techhub |

### Feature comparison

**Native** · **Techhub** replaces the comparison symbols with icons.

| Feature | Basic | Pro |
| --- | :---: | :---: |
| Local notes | ✓ | ✓ |
| Team collaboration | — | ✓ |
| Custom permissions | X | ✓ |

✓ Supported · X Unsupported · — Not applicable

### Status markers

**Native**

| Highlight | Inline code | Plain text |
| --- | --- | --- |
| ==Done== | `Awaiting review` | Not started |

### Note cohorts

**Techhub** · Groups notes in this vault by creation month.

```techline
cohort-table
```

## Text and links

### Heading levels

**Native**

<h1>Heading 1 · Techhub</h1>
<h2>Heading 2 · Workspace</h2>
<h3>Heading 3 · Components</h3>
<h4>Heading 4 · Details</h4>
<h5>Heading 5 · Notes</h5>
<h6>Heading 6 · Caption</h6>

### Body text

**Native**

We finished the home page layout today. The next review is on Friday. System font · 0123456789

### Emphasis

**Native**

**Bold** · *Italic* · ***Bold italic*** · ~~Canceled~~ · ==Highlight== · `Inline code`

### Internal links

**Native**

[[#Image cards|Image cards]] · [[#Task list|Task list]] · [[#Project status|Jump to project status]]

### External links

**Native**

[Techline](https://github.com/latenors/techline) · [Obsidian](https://obsidian.md/)

### Tags

**Native** · **Techhub** adds colors to tag outlines.

#Design #Project/Review #Techline

### Divider

**Native**

---

## Lists and directories

### Unordered list

**Native** · **Techhub** selects icons based on each entry.

- **Maya** updated the home page *09:42*\
  Design · Adjusted heading and card spacing
- **Jonas** published a preview *10:16*\
  Development · Added a narrow layout
- **Lin** finished the first review *11:30*\
  Testing · Passed 12 checks
- **Maya** summarized the feedback *14:05*\
  Documentation · Added handoff notes

### Ordered list

**Native** · **Techhub** adds handles for reordering the actual list.

1. **Check search ranking** *Tomorrow*\
   APP-397 · Search
2. **Add company details to invoices** *Wednesday*\
   FIN-405 · Billing
3. **Fix checkout alignment** *Today*\
   UI-412 · Checkout
4. **Check the mobile menu** *Friday*\
   UI-418 · Navigation

### File tree

**Native** · **Techhub** adds folder controls. These file names link to sections in this note.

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

### Directory tree

**Native**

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

## Cards and boards

### Image cards

**Native**

> [!cards]
> > [!card|app] Tidepool app
> > Mobile health app
>
> > [!card|brand] Halden rebrand
> > Brand identity and colors
>
> > [!card|icons] Fieldnotes icons
> > Icons and visual guidelines

### Text cards

**Native**

> [!cards]
> > [!card] Design
> > Set type, spacing and colors.
>
> > [!card] Development
> > Write in Markdown syntax.
>
> > [!card] Review
> > Test wide and narrow layouts.

### Sprint board

**Native**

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

## Tasks and progress

### Task list

**Native** · **Techhub** adds counts and a status picker.

- [x] **Create a workspace**
- [ ] **Check the layout** #Active
- [ ] **Confirm delivery** #Queued

In the preview below, choose a category and a status to see the task count change. Use `- [ ]` and `- [x]` to record completion. Add an `#Active` tag to describe progress.

```techline-preview
tasks
```

### Multiple stages

**Native** · **Techhub** adds a stage picker.

> [!stages] Page review
> 1. Prepare
> 2. **Verify**
> 3. Review
> 4. Archive

Switch states to inspect the current stage and history. Start with `[!stages]` and bold the current step. Add `|done` for a finished workflow or `|blocked` for a blocker.

```techline-preview
stages
```

### Work and deployment

**Native** · **Techhub** turns this table into a filterable timeline.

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

### Timeline

**Native**

> [!abstract] Release history
> 1. **Monday** · Choose fonts and colors
> 2. **Wednesday** · Finish the desktop layout
> 3. **Friday** · Publish the theme

## Interaction and decisions

### Prompt template

**Native**

> [!example|prompt] Document summary
> Summarize the material below. List the key findings, open questions and evidence for each.
>
> **Source** · Paste the original text here.

### Conversation

**Techhub**

Switch speakers and message types. Copy the exchange and replace the names and messages.

```techline-preview
dialogue
```

### Decision form

**Techhub** · This saved example can be edited. Confirming writes to this note.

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

### Manual checklist

**Techhub** · Saving updates the checklist in this note.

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

## Callouts and folding

**Native**

> [!tip]+ Reuse a layout
> Switch to Source mode and copy the entire callout, including the leading quote marks.

**Techhub**

Choose a callout type to compare its icon and color. Try fixed, expanded and collapsed views.

```techline-preview
callouts
```

### Frequently asked questions

**Native** · **Techhub** adds a question picker.

> [!question]- How do I reuse an example?
> Copy its Markdown in Source mode and paste it into another note.

Pick a question and click the title to toggle its answer. `[!question]+` starts open and `[!question]-` starts closed.

```techline-preview
faq
```

## Code and math

### JSON

**Native**

```json
{
  "theme": "Techline",
  "light": true,
  "radius": 16
}
```

### JavaScript

**Native**

```javascript
const title = "Techhub"
console.log(title)
```

### Plain text

**Native**

```text
Templates/
├── Design.md
├── Project.md
└── index.md
```

### Inline math

**Native**

The area of a rectangle is $A = w \times h$.

### Display math

**Native**

$$
P = \frac{18}{24} \times 100\% = 75\%
$$

## Mind maps and diagrams

### Branch and merge

**Native**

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

### Flowchart

**Native**

```mermaid
flowchart LR
  A[Design] --> B[Development] --> C[Verify]
  C --> D[Archive]
```

### Sequence diagram

**Native**

```mermaid
sequenceDiagram
    participant A as Design
    participant B as Development
    A->>B: Send design files
    B-->>A: Return a preview
```

## Data and charts

### Folder rankings

**Techhub** · Ranks folders by note count in this vault.

```techline
leaderboard
```

### Activity bars

**Techhub** · Counts each note once by its last edit.

```techline
streak-peek-card
```

### Summary statistics

**Native** · **Techhub** plots the series below the table.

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

### Conversion funnel

**Native** · **Techhub** adds a funnel with segment filters.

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

### Pie chart

**Native** · **Techhub** adds an interactive legend.

```mermaid
pie title October expenses (CNY)
    "Housing" : 1250
    "Food" : 486
    "Shopping" : 398
    "Travel" : 313
    "Entertainment" : 214
    "Subscriptions" : 87
```

### Market and trends

**Native** · **Techhub** plots each series and compares periods.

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

## Quotes and footnotes

### Quote

**Native**

> Give each card ==one topic== so readers can see the main point.
>
> *Design review · Layout notes*

### Nested quote

**Native**

> Review notes
> > Make the title easy to distinguish from the summary.

### Block embed

**Native**

This sentence is the source of the embed below. ^techhub-sample

![[#^techhub-sample]]

### Footnote

**Native**

The chart tables use sample figures.[^sample]

[^sample]: The activity and folder widgets use your vault. The funnel and market figures are fictional.

[[#Techline Showcase|Back to top]]
