# The Research Lab · Session 3

Participant page for **SRMD USA AI Training · Session 3 · Research, Content & Presentations**.
Same look and layout as the Session 2 *Seva Detective* case file: a top tab per lab and a sticky step list on the left. All the steps sit on one scrolling page, so there are no Next buttons.

| Tab | What participants do | Output |
|---|---|---|
| **Start** | Sign in to Gemini and Claude, turn on file creation | — |
| **Lab 1 · Deep Research** | Build a Deep Research prompt: question → people → sources → output → ground rules | Prompt to paste into free Gemini or ChatGPT Deep Research (+ `.md` download) |
| **Lab 2 · Research skill** | Set up a multi-round, multi-persona research skill | `deep-research-council.zip` to upload in Claude → Customize → Skills |
| **Lab 3 · Learning page** | Pick sections for an interactive learning page | Prompt to paste into Claude |

Everything runs in the browser. There's no server and no tracking, and choices are saved in the participant's own browser only.

## Files

- `src/index.template.html`: the page
- `skill/deep-research-council/`: the skill that Lab 2 packages (SKILL.md + references)
- `build.py`: bundles the skill into the page and writes `public/index.html`
- `public/`: what Cloudflare Pages serves

## Build & deploy

```bash
python3 build.py              # rebuild public/index.html after editing src/ or skill/
npx wrangler pages deploy public --project-name srmd-research-lab
```

Or connect the repo in Cloudflare Pages with **Build command:** `python3 build.py` and **Output directory:** `public`.

---
SRMD USA · AI Training · by SRMD Tech Team
