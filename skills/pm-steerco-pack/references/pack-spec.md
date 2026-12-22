# Pack spec

The spec is one JSON file: `meta` plus a list of `slides`. `assets/example-spec.json` shows every slide type filled in. Status values are always one of `on_track`, `at_risk`, `off_track`, `not_started`, `complete`.

## meta

```json
"meta": {
  "project": "Online Booking Platform",
  "meeting_date": "17 December 2026",
  "data_as_at": "15 December 2026",
  "prepared_by": "Project Manager",
  "version": "1.0, pre-read",
  "classification": "Internal"
}
```

A `version` containing the word "final" makes the build refuse any DATA NEEDED marker.

## Fields every content slide has

| Field | Meaning |
| --- | --- |
| `type` | `decision`, `summary`, `schedule`, `budget`, `table`, `two_tables` or `points` |
| `eyebrow` | Short section label above the title |
| `title` | The conclusion as a sentence |
| `title_focus` | A phrase copied exactly from the title, shown in the focus colour |
| `source` | The source line in the footer. Required |

## cover

```json
{"type": "cover", "eyebrow": "Steering committee pack", "status": "at_risk", "headline": "..."}
```

## decision

```json
{
  "type": "decision",
  "table": {
    "columns": ["What changes", "A · Hold scope", "B · Defer linking · Recommended", "C · Add vendor testers"],
    "recommended": 2,
    "bold_cells": [[0, 2], [1, 2]],
    "rows": [["Go-live", "15 Mar 2027, 10 days late", "1 Mar 2027, on baseline", "8 Mar 2027, 5 days late"]]
  },
  "why": {"label": "Why option B", "text": "..."},
  "deadline": {"label": "If no decision by 22 Dec", "big": "8 Jan", "text": "..."},
  "how": {"label": "How to decide", "text": "..."},
  "noting": {"label": "For noting, no decision needed", "text": "..."}
}
```

- `recommended` is the column index (the first column, the row labels, is 0).
- With three or more options the table runs full width, with `why` and `deadline` beneath it. With two options the table sits left and the `deadline` block right; `how` and `noting` are used in that layout.
- `deadline.text` is required. `big` is optional: a date or figure shown large.
- `bold_cells` and `highlights` are `[row, column]` pairs counting body rows from 0.

## summary

```json
{
  "type": "summary",
  "hero": {
    "status": "at_risk", "trend": "↓ Worsening, was On track", "confidence": "Amber",
    "figures": [{"label": "Go-live slip", "value": "10 days", "note": "15 Mar, was 1 Mar"}]
  },
  "tiles": [{"name": "Schedule", "status": "at_risk", "trend": "↓ was On track", "basis": "..."}],
  "changed_label": "Changed since the 19 November meeting",
  "changed": ["...", "..."]
}
```

Up to three `figures`, five `tiles` and four `changed` items. Choose figures a sponsor would ask for first: the slip, the cost variance, the decision date.

## schedule

```json
{
  "type": "schedule",
  "axis": {"start": "2026-08-01", "end": "2027-03-31"},
  "today": "2026-12-17",
  "milestones": [
    {"name": "Build complete", "baseline": "2026-11-27", "actual": "2026-12-04", "status": "on_track", "label": "+5 days, 4 Dec"},
    {"name": "Go-live", "baseline": "2027-03-01", "forecast": "2027-03-15", "status": "at_risk", "label": "+10 days, 15 Mar", "focus": true}
  ],
  "note": "..."
}
```

Dates are ISO. Give `actual` for finished milestones and `forecast` for the rest. Baseline is drawn outlined, actual solid, forecast hatched. Mark one milestone `focus`. Four to seven milestones; start the axis at the first of a month.

## budget

```json
{
  "type": "budget",
  "kpis": [
    {"label": "Approved budget", "value": "$4.20m", "note": "..."},
    {"label": "Variance", "value": "+3.1%", "status": "on_track", "note": "On track, ↓ worsening", "focus": true}
  ],
  "bars": {"approved": 4.20, "actual": 2.61, "forecast_to_complete": 1.72, "format": "${:.2f}m"},
  "note": "..."
}
```

Up to four `kpis`, one with `focus`. `bars` takes plain numbers in one unit; `format` is how they are printed. Leave `bars` out if the figures are not available, and never estimate them.

## table

```json
{
  "type": "table",
  "table": {
    "columns": ["ID", "Risk or issue", "Rating", "Movement", "Owner", "Next action and due date"],
    "widths": [110, 610, 150, 170, 240, 400],
    "highlights": [[0, 2], [1, 2]],
    "bold_first_col": false,
    "rows": [["I-03", "...", "High", "New", "Solution Architect", "..."]]
  },
  "note": "...",
  "note_style": "plain"
}
```

`widths` are relative. `highlights` shades and bolds cells in the focus tint. `note_style: "plain"` prints the note as a quiet line; otherwise it is a callout. Used for risks and issues, and for the tolerance appendix.

## two_tables

```json
{
  "type": "two_tables",
  "left_width": 960,
  "left": {"label": "Dependencies outside the project", "columns": [...], "widths": [...], "rows": [...], "highlights": [[0, 3]]},
  "right": {"label": "Change requests", "columns": [...], "rows": [...]},
  "note": "..."
}
```

`left_width` is out of 1680. Used for dependencies with change requests, and next period with actions.

## points

```json
{
  "type": "points",
  "lead": "One sentence that frames the slide.",
  "columns": [
    {"label": "Why now", "items": ["First point.", "Second point."], "focus": true},
    {"label": "What changes", "items": ["..."]},
    {"label": "What we need", "items": ["..."]}
  ],
  "note": "..."
}
```

One to three columns of short points, each under a label. Use it for slides that are words rather than data: purpose and scope, ways of working, roles, what changes for whom, lessons. Keep each point to one or two lines and each column to five points. Other pack skills (kickoff, CAB, change brief, business case) build their decks with this same script and these slide types.
