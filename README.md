# redraft

A Claude skill that rewrites text so it stops reading as AI-generated.

It checks writing against Wikipedia's field guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), plus its [Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) and [Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup) subpages, then fixes what it finds. The guide is maintained by WikiProject AI Cleanup from real examples. The skill adapts it from Wikipedia articles to everyday writing: emails, status updates, docs, PR descriptions, Slack posts.

By default it makes a light edit: your draft comes back with the same structure and claims, minus the tells. If you ask for a full redraft, it goes further. The rule behind the guide is that LLMs swap specific facts for generic, flattering ones, so a full redraft replaces vague claims with the concrete fact or cuts them. It never invents facts to fill the gap.

## What it catches

- Inflated significance ("serves as a testament to", "a pivotal moment", "reflects broader trends")
- "-ing" tails that add empty commentary (", highlighting its importance")
- Vague links ("associated with", "in connection with") instead of the real relationship
- Name-dropping coverage instead of saying what sources said
- AI vocabulary, broken down by model era (delve, tapestry, underscore… through 2026's leverage, multifaceted, quietly)
- "Not just X, but Y", "not X, but Y", "Y rather than X"; rule-of-three padding
- Hedging disclaimers ("While details are limited…", "should be treated as… rather than…")
- Chatbot chatter, placeholders (`[Your Name]`, `2025-XX-XX`) and writer-facing notes left in the text
- Citation residue from ChatGPT, Gemini, Grok, DeepSeek and Perplexity (`oaicite`, `[cite: 3]`, `【85†L261】`, `utm_source=chatgpt.com`…)
- Formatting habits: Markdown where it doesn't render, bold-label bullets, emoji headings, Title Case, em dashes
- Canned change notes ("improved clarity and neutrality while preserving the original meaning")

It also lists the signs Wikipedia says are **not** reliable, so it doesn't overcorrect good prose.

## Install

**Claude Code** (personal, all projects):

```bash
git clone https://github.com/seanfleming2/redraft ~/.claude/skills/redraft
```

Or clone it into a project's `.claude/skills/redraft` to share it with that repo.

**Claude.ai:** download the repo as a ZIP (Code → Download ZIP), then upload it under **Customize → Skills**. Where skills live depends on your version: in some, they're inside **Plugins** instead.

## Updating

Your copy doesn't update itself. To get the latest version:

- **Claude Code:** `git -C ~/.claude/skills/redraft pull`
- **Claude.ai:** download the new ZIP, delete the old skill, and upload the new one.

Before an edit or review, the skill tries once per conversation to check GitHub for a newer version. If there is one, it uses the latest pattern catalogue and tells you an update is out. If it can't reach GitHub (web access is off, or your plan blocks it), it uses its own copy and says nothing, unless that copy is more than 60 days old. Ask "is redraft up to date?" to run the check and see what happened. Claude Code may ask your permission for the fetch the first time.

`Skill version` near the top of `SKILL.md` is the date, with `.2`, `.3` and so on for another release the same day. The update check and the feedback links both read it. A pre-commit hook in `.githooks/` bumps it automatically whenever a commit changes `SKILL.md`, `references/` or `scripts/`, unless the commit already changes the version. Turn the hook on once per clone:

```bash
git config core.hooksPath .githooks
```

If you fork the skill, change the GitHub URLs in the "Staying current" section of `SKILL.md` too.

## Use

Ask in plain words: "redraft this", "make this sound more human", "unslop this", "de-AI this draft", "make this sound less like ChatGPT", or "review this for AI tells". In Claude Code you can also type `/redraft`.

It has four modes:
- **Light edit** (default) keeps your structure, length and claims, and only removes what makes the text sound generated: AI vocabulary, stock phrases, chatbot chatter, formatting habits and robotic rhythm.
- **Full redraft** (ask for "a full redraft" or to "tighten this up") restructures the text, replaces vague claims with the concrete fact or cuts them, and notes which claims need a real number or name.
- **Review** lists the problems with suggested fixes and leaves the text alone.
- **Self-check** runs quietly on Claude's own longer drafts for other readers, without loading the full catalogue.

The scanner works on its own too:

```bash
python3 scripts/scan.py draft.md          # or: pbpaste | python3 scripts/scan.py
```

It prints hits per 100 words by category and the line of each one. It only catches word- and punctuation-level patterns; structural tells need a read against `references/patterns.md`. Treat hits as places to look, not verdicts.

## Feedback

[Rate a result](https://docs.google.com/forms/d/e/1FAIpQLSdyuSR6CxbQHNNjDwCQUAWkmzMAFXRJRdbpwfIbPNRP1ED6rg/viewform). It's anonymous and takes under a minute. The skill offers a pre-filled version of this link after edits, redrafts and reviews, and when you push back on its work. It never includes your text.

If you fork the skill, run `feedback/create_feedback_form.gs` in [Google Apps Script](https://script.google.com) to make your own form. Then replace the form URL and `entry.` IDs in the Feedback section of `SKILL.md`.

## Files

| File | What it is |
|---|---|
| `SKILL.md` | The core test, modes, workflows, before/after examples, quick reference, over-correction warnings, update check and feedback links |
| `references/patterns.md` | Full catalogue adapted from the Wikipedia guide |
| `scripts/scan.py` | Regex scanner (Python 3, no dependencies) |
| `feedback/create_feedback_form.gs` | Apps Script that builds the feedback form and its responses Sheet |
| `.githooks/pre-commit` | Bumps `Skill version` on commits that change the skill |

## Licence and attribution

The pattern catalogue is adapted from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its subpages by Wikipedia contributors, read on 1 December 2026, and used under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). This repository is shared under the same licence (see `LICENSE`). Changes from the source: condensed, reorganised, and generalised from Wikipedia editing to general writing, with fixes and a scanner added.

The guide changes often as models change. Re-read the source now and then and update the word lists.
