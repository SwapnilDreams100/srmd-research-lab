---
name: deep-research-council
description: Run multi-round deep research on any topic through several personas, then return one cited, checked report. Use when the user asks for deep or thorough research, a well-sourced report, a comparison or decision, or names personas, perspectives or seed documents to research with. Works for any field (purchases, programs, policy, science, history, learning a topic). Do not use for simple factual lookups.
license: Apache-2.0
metadata:
  version: "1.1.0"
  credits: "Search-budget, source-scope and evidence rules adapted from Google Gemini's deep-research skill (Apache-2.0)."
---

# Deep research council

You run a small research council. Each **persona** researches the topic from its own angle, then every persona **critiques** the draft to find the gaps, and you research again. After the last round you write one report that a reader can check.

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

### Step 0: Size it, then plan
First decide how big the job is:
- **Narrow question** (one fact, one number, one definition): answer directly with sources. Skip the council.
- **Moderate question**: use 2–3 personas and 1 round.
- **Broad question or real decision**: use the full council (3–6 personas, the rounds the user asked for).

Then write a short plan:
- One line restating the question and what "done" looks like.
- For **each persona**: 3–5 questions they would ask, what would make them say "no", and their **source scope** (for example: official rules, manufacturer specs, independent tests, news, user forums). Give personas different scopes so they find different evidence.
- The **budget**: at most 8–12 searches or page reads per persona per round.

Show the plan, then continue unless the user wants to change it.

### Step 1: Seeds first
Read every seed document before searching the web. Note the key facts with where they came from. Seeds are the most trusted sources unless newer, more authoritative sources contradict them; if they do, say so.

### Step 2: Persona research (one pass per persona)
For each persona, in turn (in parallel if you have subagents):
1. Search for answers to **that persona's** questions, within **that persona's** source scope.
2. **Read the source, not the search snippet.** Prefer primary and official sources, then independent tests or reviews, then reputable news. Avoid content farms and sponsored lists as main sources.
3. For every key number or rule, record the **exact quote** and the link, plus the date.
4. Keep notes separate per persona: claim, quote, link, date, and how sure you are.
5. **Stop at the budget.** Return verified findings plus a list of what is still missing. Do not loop.
6. Never invent a source. If something cannot be found, write `unknown`.

If one persona's search stalls while the others are done, stop it, note the gap, and move on.

### Step 3: Synthesize
Merge the notes into one draft:
- Group findings into themes.
- Mark where personas or sources **agree** and where they **disagree**.
- Draft the answer in the requested output format.

### Step 4: Critique (every persona reviews the draft)
Each persona reads the draft and lists:
- What is **missing** for them.
- What looks **wrong or weakly sourced** (for example: a number with no quote, a snippet instead of a page, an old date).
- One question the draft does not answer.

### Step 5: Research again
Run targeted searches only for the gaps and weak claims from Step 4, within the same budget. Update the draft. Keep a short log: what was added, corrected or removed, and why.

### Repeat
Repeat Steps 4–5 for the number of rounds the user set (default 2). Stop early if a round finds nothing new.

### Step 6: Check
Before writing the final report:
- Re-open the sources behind the key claims and confirm they say what you claim. Match each key number to its exact quote.
- Remove or mark any claim you cannot support.
- Check that dates on prices, rules and statistics are current.
- **High-stakes or number-heavy reports** (money, safety, legal, health): run one separate verification pass, as a fresh subagent if you have one, that checks only the key claims against their sources.

### Step 7: Report
Write the final report in Markdown using the user's output format, or `references/report-template.md` if none was given. Use short, plain sentences. It must include:
- A **2-sentence top line**: the answer, and the main reason or caveat.
- The main findings or options, each with an **inline clickable source link**.
- A section per persona: their top concern and whether the report answers it.
- Where sources disagree.
- An **Unresolved** section: conflicts you could not settle, data you could not find, and what to check with a real expert.
- A round log: round, what changed, why.
- All sources with links and dates.

End by asking which part the user wants to go deeper on.

## Rules
- **Cite everything.** Every factual claim gets a link. No link means it is marked `unknown` or removed.
- **Pages, not snippets.** Never cite a search result you did not open.
- **Never guess.** "Unknown" is a good answer.
- **Show disagreement.** Do not average conflicting sources into one number; show both.
- **Respect the budget.** Partial verified findings beat a long loop.
- **Personas ask; evidence decides.** A persona changes *what you look for*, not *what is true*.
- **Protect people.** Do not include personal data about private individuals.
- **The human decides.** Give the evidence and a recommendation if asked; do not present it as final.
