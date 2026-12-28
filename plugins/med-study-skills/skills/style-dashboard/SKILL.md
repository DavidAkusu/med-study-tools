---
name: "style-dashboard"
description: "Use when the student wants to change how their Block Dashboard looks: colors (hex codes, a palette, a brand kit, a screenshot, or 'make it more X'), fonts, dark mode, the seasonal falling decorations, or the handwritten notes."
---

# Style Dashboard

The dashboard has two ways to change its look. Both write the same theme object, so they never fight:

| Who changes it | Where | Stored in | Wins? |
|---|---|---|---|
| The student, by hand | The **Look** tab in the dashboard (color pickers, hex boxes, font menus, presets, Save) | The dashboard database, doc `settings/theme` (syncs to every device) | Yes, a saved Look-tab theme overrides the built-in one |
| Claude, with this skill | The `THEME` block in the page source | The published page | Used when no Look-tab theme is saved |

## 0. Read first
1. `student-profile.md` → the **Look** section and the dashboard link.
2. Check whether a Look-tab theme is already saved: read the dashboard database, collection `settings`, doc `theme`.
   - **If it exists**, it is what the student actually sees. Start from it, not from the page source, and write your result back to that doc too (step 4), or your change will look like it did nothing.

## 1. Get the look from the student
Accept whatever they give, and turn it into tokens:
- **Hex codes** ("#fbf4f6, #9c3d63 …") → assign by role (step 2). If they list them without roles, ask once, or use the order the Look tab uses: background, cards, soft fill, borders, text, quiet text, accent 1, accent 2, accent 3, highlight.
- **A palette site link or a screenshot** (Coolors, Canva, Pinterest) → read the colors off it and list them back with your role guesses before applying.
- **Words** ("sage and cream", "make it more pink", "less busy", "like my Notion") → propose 2 options as small swatch rows (hex + role) and let them pick. Change only what they asked about; keep the rest.
- **Fonts** → any Google Fonts family, by exact name. If they name a paid font (e.g. one from Creative Market), say it can't be loaded on a hosted page and offer 2–3 free look-alikes from Google Fonts.
- **Dark mode**: ask whether they use it. If yes, make a dark set too (step 2). If they don't care, leave `dark` empty and the default dark palette stays.

**Checkpoint:** show the theme as a short table (role · light hex · dark hex) plus the font names, and wait for a yes before publishing.

## 2. Build the theme object
```js
const THEME = {
  light: { bg:'#fbf4f6', surface:'#fffbfc', sunk:'#f3e3e8', line:'#e8cfd7', ink:'#4a2433', muted:'#87606f',
           hema:'#9c3d63', eosin:'#c2678a', rose:'#6b4e9c', accent2:'#d9a441' },
  dark:  { bg:'#22161b', surface:'#2c1d24', sunk:'#36242c', line:'#4a3240', ink:'#fbeff3', muted:'#d1b2be',
           hema:'#e88db0', eosin:'#f0a3bf', rose:'#b9a2ea', accent2:'#ecc06b' },
  fonts: { display:'DM Serif Display', serif:'Playfair Display', body:'Nunito', hand:'Caveat' },
  decorations: 'off',
  notes: { tagline: 'one lecture at a time', cheer: 'lock in', close: 'almost there!' }
};
```
| Token | Role on the page |
|---|---|
| `bg` | page background |
| `surface` | cards, panels |
| `sunk` | soft fill: filter bars, chips, tab bar |
| `line` | borders, dividers |
| `ink` | main text |
| `muted` | quiet text, labels |
| `hema` | accent 1: links, sprig, block name, primary buttons |
| `eosin` | accent 2: countdown, handwritten notes |
| `rose` | accent 3: tags |
| `accent2` | highlight: decorations, warm details |
| `good` / `warn` / `bad` | correct / heads-up / wrong (optional; keep defaults unless asked) |

Rules:
- Hex only, 6 digits (`#a1b2c3`). Only include tokens you are changing; anything left out keeps the default.
- The soft tints (`hema-soft`, `eosin-soft` …), the falling leaves and the background glow are mixed from the main colors automatically. Set a `-soft` token only if the student asks for a specific tint.
- **Dark set:** dark `bg`/`surface`/`sunk`/`line` with light `ink`, and lighter, less saturated accents than the light set. Never reuse light hex values in dark mode.
- **Readability (required):** check contrast before you show the checkpoint, with WCAG ratios: `ink` on `bg`, `ink` on `surface`, `muted` on `surface` ≥ 4.5:1; `hema` and `eosin` on `surface` ≥ 3:1. Do it for both modes. If a pair fails, darken or lighten that color slightly and say which one you nudged and why. (The Look tab shows the same checks live.)
- `fonts`: `display` = headings, `serif` = the title accent ("· Block 1"), `body` = everything else, `hand` = handwritten notes. Pick a hand font that's readable at 24 px.
- `decorations`: `'off'` by default. Turn them on only if she asks, and keep what a dashboard already has when you change something else. `'auto'` (changes with the season: snowflakes Dec–Feb, spring flowers Mar–May, suns and birds Jun–Aug, leaves Sep–Nov), or pin one: `'fall'`, `'winter'`, `'spring'`, `'summer'`. Old themes with `true`/`false` still work (= `'fall'`/`'off'`).
- `notes`: the handwritten notes, max 40 characters each: `tagline` (next to the title), `cheer` (on the exam countdown), `close` (countdown in the last 2 days). Leave one out to keep the default. Students can also type these in the Look tab.

## 3. Publish
1. Read the live dashboard first (Artifact read with its link), and build from that version.
2. Replace the `THEME = { … }` block (it sits right after the `imgdata` script, inside the "LOOK" comment) with the new object. Change nothing else.
3. Republish to the **same link**. Don't re-declare capabilities: `db`, `sample` and `user` (and the db privacy rule) carry over.

## 4. If a Look-tab theme was saved
The saved one wins, so also write your theme to the database: collection `settings`, doc `theme`, the same object as JSON (`{"light":{…},"dark":{…},"fonts":{…},"decorations":"off","notes":{…}}`). No republish is needed for that part; open dashboards update live.
If the student wants to go back to the built-in look, delete that doc.

## 5. Save it and report
- Update **Look** in `student-profile.md`: preset or palette name, the light/dark hex sets, the fonts, decorations (season or off), handwritten notes.
- Reply in one or two lines: what changed, any color nudged for readability, and that they can fine-tune it themselves in the **Look** tab (pickers, hex boxes, "Copy theme code" to send a theme back to Claude).

## Going the other way
If the student styled it in the Look tab and wants it "baked in" (for a new term's dashboard, or to share), ask them to press **Copy theme code** and paste it, or read `settings/theme` from the database, then put it in the new page's `THEME` block.
