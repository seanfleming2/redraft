---
name: unslop
description: Rewrite text so it stops reading as AI-generated ("slop"). Finds and fixes the tells catalogued in Wikipedia's "Signs of AI writing" field guide: inflated significance, AI vocabulary (delve, tapestry, testament, underscore, pivotal…), negative parallelisms ("not just X, but Y"), rule-of-three padding, "-ing" tail analysis, vague attribution, hedging disclaimers, chatbot chatter, Markdown/bold/emoji overuse, em-dash habits, title-case headings, canned conclusions. Use when the user says "unslop", "de-AI", "make this sound less like ChatGPT/AI", "humanise this", "remove the AI tells", "tighten this up so it doesn't sound generated", or asks to review a draft, email, doc, post, or update for AI-sounding writing. Also use on your own drafts before handing over prose that other people will read.
---

# Unslop

Turn generated-sounding prose into plain, specific writing a person would sign their name to.

The source is Wikipedia's field guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its Style and Markup subpages. The full catalogue, adapted for general writing, is in `references/patterns.md` (next to this file). Read it the first time you use this skill in a session.

## The one idea behind all of it

LLMs regress to the mean. They swap a specific, unusual fact for a generic, flattering one: "invented the first train-coupling device" becomes "a revolutionary titan of industry." Almost every tell below is a symptom of that.

So the fix is not swapping banned words for synonyms. Wikipedia warns that patching surface signs only makes slop harder to spot. The fix is:

1. **Say the concrete thing.** Replace the vague claim with the actual fact, number, name, or example.
2. **If there is no concrete thing, cut the sentence.** Don't invent specifics to fill the gap. Never add facts that weren't in the source text or supplied by the user.

## Workflow

1. **Get the text.** From the user's message, a file, or your own draft. Note the genre and audience (email, exec update, doc, Slack message, article). Register should match genre; an exec update and a Slack reply want different things.
2. **Scan.** Run `scripts/scan.py` from this skill's folder for a quick first pass over vocabulary and mechanical tells:
   ```bash
   python3 <skill-dir>/scripts/scan.py <file>        # or pipe text on stdin; --all lists every em dash and curly quote
   ```
   It only catches word- and punctuation-level patterns, chatbot citation artefacts, and placeholders. Then read the text yourself against `references/patterns.md` for the structural ones (inflated significance, superficial analysis, formulaic conclusions, rule of three, vague association) that a regex can't judge.
3. **Weigh by density, not single hits.** One "crucial" means nothing. Five tells in a paragraph means rewrite the paragraph, not five words. Prioritise the **strong** tells in the reference (marked ★).
4. **Rewrite.** Apply the fixes below. Keep every fact, figure, name, caveat, and commitment from the original. Keep the author's voice where it isn't slop (their jargon, their humour, British/American spelling).
5. **Return.** By default give the cleaned text, then a short list of the main changes grouped by pattern (not every word). If the user asked only for a review, list findings with the offending phrase quoted and a suggested fix, and don't rewrite. If you had to cut a claim because nothing concrete backed it, say so, so the author can add the real fact.

## Core fixes (cheat sheet)

| Tell | Instead |
|---|---|
| "serves as / stands as / represents / functions as a" | "is" |
| "boasts / features / offers / maintains" (meaning *has*) | "has" |
| "plays a pivotal/crucial/key role in" | say what it actually does |
| "is a testament to / underscores the importance of / highlights its significance" | delete, or state the evidence plainly |
| Sentence ending ", highlighting/underscoring/reflecting/ensuring/fostering …" | cut the tail, or make it its own sentence with a real claim and source |
| "not just X, but Y" / "It's not X, it's Y" / "Y rather than X" | say Y. Only contrast with X if a reader actually believes X |
| Lists of three adjectives or phrases | keep the one or two that are true and matter |
| "associated with / connected to / in connection with / ventured into X as" | the actual relationship: "was CEO of", "funded", "wrote", "was a candidate" |
| "has been featured in national media outlets / has received independent coverage" | say what the coverage said, or drop it |
| "records/databases/his profile identify him as" | state the fact, cite the source |
| "has shaped discussions about X, Y, and Z" | delete, or name who changed what |
| "Experts argue / observers note / described in scholarship / several sources" | name the source, or drop the attribution |
| "Despite its X, it faces challenges… Despite these challenges…" | list the specific problems, no uplifting wrap-up |
| "In summary / In conclusion / Overall," + restatement | delete; end on the last real point |
| "While details are limited… based on available information… should be treated as… rather than…" | say what is known; flag a genuine gap once, briefly |
| "It's important to note that" | delete the preamble, keep the note |
| "Certainly! / Great question / I hope this helps / Let me know if…" | delete |
| `[Placeholder]`, `2026-xx-xx`, `INSERT_URL_HERE`, `example.com/source1`, `(If available)` | fill with the real value or flag to the user. Never ship |
| Tool residue: `oaicite`, `citeturn0search0`, `[cite: 3]`, `(start_span)`, `【85†L261】`, `[web:1]`, `:::writing{…}`, `?utm_source=chatgpt.com` | remove; check the claim it was attached to |
| "ensured compliance with… while preserving the original meaning" (change notes, commits) | say what actually changed |
| Writer-facing notes: "Delete this before submitting", "Reviewer note: this draft is neutral and well-sourced" | delete |
| Bold sprinkled through prose; bold-label bullet lists; emoji headings | plain prose; bold only for true warnings or UI labels |
| Title Case Headings; an H1 repeating the title; headings with nothing under them but more headings | sentence case; drop the redundant ones |
| Tiny 3-row tables | a sentence |
| Em dashes everywhere (spaced " — ") | commas, colons, parentheses, or two sentences. Keep the odd one where it's the best mark |
| "utilise, commence, endeavour, facilitate, passed away" | "use, start, try, help, died" |

## Don't over-correct

Wikipedia lists these as **unreliable** signs. Don't "fix" them for their own sake:

- Good grammar, formal register, or long words in a formal genre.
- A mix of casual and formal tone.
- Occasional transition words (Additionally, However, Notably).
- A single em dash, a single triad, a single "however". Rhythm needs some of these.
- Curly quotes, if the destination (Word, Google Docs, published copy) uses them anyway.

Also avoid trading one tic for another. Wikipedia notes that newer models, trained away from em dashes, now overuse commas, full stops, and uniform 8–20-word sentences, with words like *clearer, practical, steady, quietly, matters, leverage, foster*. Vary sentence length. Don't chop everything into short declaratives.

## Checking your own writing

Before handing over prose for other people (status updates, emails, docs, PR descriptions), run a quick self-pass: scanner, then the strong tells. The article singles out two Claude habits: a July 2026 study found Claude the only current model using more em dashes than professional writers, and Claude defaults to Markdown even where it won't render. Other common ones in Claude's output: "not X but Y" / "Y rather than X" framing, rule-of-three lists, bold-label bullets, and closing summaries that repeat the body.
