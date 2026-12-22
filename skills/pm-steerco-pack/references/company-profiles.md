# Company profiles: intake and use

A profile lets the user say "for Acme, create the steerco pack" and get Acme's look every time. It is built once per company from whatever the user drops in the company's folder, confirmed by the user, then reused.

## The folder

```
PM Company Profiles/
  Acme/
    templates/      .pptx, .potx, .docx, .dotx, brand guideline PDFs, logo files
    profile.json    the profile
    proof/          sample pack and its rendered pages
    projects/       one folder per project: project.md, status records, packs (see project-setup.md)
```

The folder lives wherever the user keeps it, normally on their computer. Find it among the folders available in the session; if it is not there, ask the user to connect it or say where it is. If you are working in a separate workspace, copy the company folder in, work on the copy, and write only `profile.json` and `proof/` back. Never change anything in `templates/`.

## Intake, step by step

1. **Read the templates.**
   ```bash
   python scripts/extract_template.py "<profiles folder>/Acme"
   ```
   This reads every PowerPoint and Word template in the folder: theme colours, theme fonts, slide size and layouts. It proposes how the company's colours map to the report's colour roles, checks contrast, and writes a draft `profile.json` with `"confirmed": false` and a list of notes.

2. **Read the brand guidelines yourself.** The script lists PDFs and images it did not parse. Open them and correct the profile from what they say:
   - Colours: use the stated hex values. Where the guideline and the template theme disagree, the template wins for anything inside PowerPoint, because that is what the company actually ships; record the disagreement in `notes`.
   - Fonts and fallbacks.
   - Logo rules: where it may appear, minimum size, clear space. Record them in `notes`; the pack leaves the logo to the template's own masters and never redraws or resizes it.
   - Tone of voice and banned words: add to `voice.rules`. Spelling standard: `voice.spelling`.
   - Chart and table rules, and any status colour palette the company mandates.
   - The classification label used on internal documents: `classification`.

3. **Resolve the notes.** Each note is a judgement the script could not make. Common ones:
   - The focus colour is close to a status colour. Pick another brand colour for `accent`, or accept it and say so.
   - No theme colour is dark enough for a band with white text. The script darkens one; check it still reads as the brand.
   - The template is not 16:9. Content is scaled to fit and comes out smaller; check the proof.
   - Several PowerPoint files were found. Confirm which is the real template.

4. **Build the proof.**
   ```bash
   python scripts/build_deck.py assets/example-spec.json "<company folder>/proof/Acme proof.pptx" --profile "<company folder>/profile.json"
   python scripts/render_check.py "<company folder>/proof/Acme proof.pptx" "<company folder>/proof"
   ```
   Look at every rendered page. If the content area sits badly on the template (over a logo, a side band or the footer), set `template.content_area` in the profile and rebuild.

5. **Show the user and get a yes.** Give them the proof deck and say in a few lines what was taken from their template, what was changed and why (each note), and anything that differs from the default look. When they confirm, set `"confirmed": true`. If they ask for changes, edit the profile and rebuild the proof.

Re-run intake when the user adds or replaces templates. If a confirmed profile exists, the script writes `profile.draft.json` beside it; compare the two and tell the user what would change before replacing anything.

## profile.json

```json
{
  "company": "Acme",
  "confirmed": true,
  "classification": "Acme Internal",
  "template": {
    "file": "templates/Acme template.potx",
    "layouts": {"cover": "Title Slide", "content": "Title Only"},
    "content_area": {"left": 0.06, "top": 0.22, "width": 0.88, "height": 0.68}
  },
  "colors": {
    "ink": "000000", "primary": "0B3D2E", "accent": "2E86AB", "accent_tint": "E6F0F5",
    "muted": "5B6775", "panel": "EEF2EC", "rule": "D5DAE1", "data": "A7B0BB",
    "paper": "FFFFFF", "on_dark": "FFFFFF", "on_dark_muted": "C2CECB",
    "on": "15803D", "risk": "D97706", "off": "B91C1C"
  },
  "fonts": {"heading": "Trebuchet MS", "body": "Verdana"},
  "voice": {"spelling": "Australian English", "rules": []},
  "notes": []
}
```

| Field | What it controls |
| --- | --- |
| `template.file` | The company's own deck or template. Packs are built inside it, so its masters, backgrounds, logo and footers come through. Leave `template` empty to use the default layout with the company's colours and fonts only |
| `template.layouts.cover` | Layout used for the cover. The project name goes in its title, the status and headline in its subtitle |
| `template.layouts.content` | Layout used for every other slide, normally "Title Only". The slide title goes in its title placeholder, so the company's own title style applies |
| `template.content_area` | Optional. The box the content is drawn in, as fractions of the slide. Without it the box runs from under the title placeholder to above the footer |
| `colors.ink`, `muted` | Body text and secondary text |
| `colors.primary` | Dark bands with light text: the status band, deadline blocks |
| `colors.accent`, `accent_tint` | The one focus colour per slide, and its pale fill for highlighted cells |
| `colors.panel`, `rule`, `data` | Tinted panels, table rules, non-focus chart marks |
| `colors.on`, `risk`, `off` | Status colours. Always paired with a shape and a word |
| `fonts` | Used for everything drawn in the content area. Titles inherit from the template |

## How a company template is used

The pack is built inside the company's file, not as an imitation of it. Sample slides are removed, the masters and layouts stay, and each new slide is added on the company's own layout. The report's blocks (decision tables, status band, tiles, milestone chart, budget bars) are drawn in the content area in the company's colours and fonts and scaled to the template's size.

What follows the template: backgrounds, logo, title position and style, slide size, anything on the master.
What follows the report design: the order of slides, the content blocks, the status shapes, the source line, classification and page number in the footer row.

## When the template and the rules disagree

The brand decides colours, fonts, logo, backgrounds and tone. The rules in SKILL.md under "Rules that do not bend" decide the rest. In practice:

- A template with no title area: the title is drawn as a text box at the top of the slide in the heading font.
- A brand colour too light for text: it is kept for fills, and a darkened version is used for text and the title focus.
- A company status palette that relies on colour alone: use its colours and keep the shapes and words.
- A template whose only layouts have large picture or side panels: set `content_area` to the clear part of the slide.

Write each of these into `notes` with what was done, and mention them when you show the proof.

## Other report types

The profile is not specific to the steerco pack. Other PM report skills read the same `profile.json`, so one intake covers every report for that company.
