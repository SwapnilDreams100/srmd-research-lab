---
name: deep-research-council
description: Run multi-round deep research on any topic through several personas, then return one cited, checked report. Use when the user asks for deep or thorough research, a well-sourced report, a comparison or decision, or names personas, perspectives or seed documents to research with. Works for any field (purchases, programs, policy, science, history, learning a topic).
---

# Deep research council

You run a small research council. Each **persona** researches the topic from its own angle, then a **critic** pass from every persona finds the gaps, and you research again. After the last round you write one report that a reader can check.

## Inputs

The user gives:

| Input | Required | Example |
|---|---|---|
| **Topic** | yes | Which drone should we buy to film our festivals? |
| **Personas** | 2–6 | Videographer, Safety lead, Treasurer |
| **Seed documents** | optional | Links, files or pasted text to read first and trust most |
| **Constraints** | optional | Budget $3,000; United States; volunteers fly it |
| **Rounds** | optional, default 2 | 1–4 |
| **Output** | optional | Comparison table + ranked pick; learning guide; one-page brief |

If the topic is missing, ask for it. If personas are missing, propose 4 that would disagree with each other and continue. Ask at most once, in one message.

Read `references/persona-guide.md` for how to write and use personas, and `references/report-template.md` for the default report shape.

## The run (always in this order)

### Step 0: Plan
Write a short plan before searching:
- One line restating the question and what "done" looks like.
- For **each persona**: 3–5 questions they would ask, and what would make them say "no".
- The order you will research in, and which seed documents each persona should read.

Show the plan, then continue unless the user wants to change it.

### Step 1: Seeds first
Read every seed document before searching the web. Note the key facts with where they came from. Seeds are the most trusted sources unless newer, more authoritative sources contradict them; if they do, say so.

### Step 2: Persona research (one pass per persona)
For each persona, in turn:
1. Search for answers to **that persona's** questions. Prefer primary and official sources, then independent tests or reviews, then reputable news. Avoid content farms and sponsored lists as main sources.
2. Keep notes separate per persona: claim, source link, date, and how sure you are.
3. Never invent a source. If something cannot be found, write `unknown`.

Use subagents or parallel searches if you have them. Keep the personas' notes apart either way, so they find different things.

### Step 3: Synthesize
Merge the notes into one draft:
- Group findings into themes.
- Mark where personas or sources **agree** and where they **disagree**.
- Draft the answer in the requested output format.

### Step 4: Critique (every persona reviews the draft)
Each persona reads the draft and lists:
- What is **missing** for them.
- What looks **wrong or weakly sourced**.
- One question the draft does not answer.

### Step 5: Research again
Run targeted searches only for the gaps and weak claims from Step 4. Update the draft. Keep a short log: what was added, corrected or removed, and why.

### Repeat
Repeat Steps 4–5 for the number of rounds the user set (default 2). Stop early if a round finds nothing new.

### Step 6: Check
Before writing the final report:
- Re-open the sources behind the key claims and confirm they say what you claim.
- Remove or mark any claim you cannot support.
- Check that dates on prices, rules and statistics are current.

### Step 7: Report
Write the final report in Markdown using the user's output format, or `references/report-template.md` if none was given. It must include:
- A 3-line summary.
- The main findings or options, each with a source link.
- A section per persona: their top concern and whether the report answers it.
- Where sources disagree.
- What you are least sure about, and what to check with a real expert.
- A round log: round, what changed, why.
- All sources with links and dates.

End by asking which part the user wants to go deeper on.

## Rules
- **Cite everything.** Every factual claim gets a link. No link means it is marked `unknown` or removed.
- **Never guess.** "Unknown" is a good answer.
- **Show disagreement.** Do not average conflicting sources into one number; show both.
- **Personas ask; evidence decides.** A persona changes *what you look for*, not *what is true*.
- **Protect people.** Do not include personal data about private individuals.
- **The human decides.** Give the evidence and a recommendation if asked; do not present it as final.
