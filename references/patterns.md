# Patterns catalogue

Adapted from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its subpages [/Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) and [/Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup), read in full on 2026-12-01. Licensed CC BY-SA 4.0, like the source. The structure follows the article. Wikipedia-only signs (wikitext, edit summaries, Articles for Creation drafts) are rewritten here in their general form, because the same habits show up in emails, docs, commit messages and review threads.

★ = strong tell (the article calls it among the most common, most reliable, or unambiguous). Unstarred = weaker; act on it when it clusters with others.

**What the article says is most common in new AI text (Oct 2026):** Markdown in places that don't render it, AI-written change summaries, hedging disclaimers about sources, vague "associated with" connections, and undue emphasis on what records or databases "identify" the subject as.

**Scope:** the article covers informational writing. Fiction has its own tells (stock names, "whispering woods") that aren't listed here.

---

## 1. Content: inflated meaning

The root cause. LLMs regress to the mean, and RLHF smooths output further toward the broadly palatable. Specific, unusual facts are rare in training data; generic praise is common. So "inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The article likens it to shouting louder that a portrait shows someone important while the portrait fades into a blurry sketch: less specific and more exaggerated at the same time.

### 1.1 ★ Undue emphasis on significance, legacy, broader trends
Ties arbitrary details to some larger story.

Watch for: *stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider [history], solidify its role as, an important centre for, the transformative power of, this distinction matters/is important because.*

Variants:
- **Mundane topics inflated**: a name's etymology "highlights the enduring legacy of the community's resistance"; population data becomes "a lively community".
- **Hedge, then inflate**: "Though it saw only limited application, it contributes to the broader history of…". Admits the thing is minor, then claims importance anyway.
- **Biology/environment**: overstresses links to "the broader ecosystem", and belabours conservation status and preservation efforts even when the status is unknown and no efforts exist.
- **Mid-2026 on**: paired with source-talk. "The continued appearance of X in records reflects the importance of…"; "Although the figure should not be treated as exact, the episode indicates…".

### 1.2 ★ "Has shaped discussions about…"
Places the subject inside vague public debate: *has generated debate about, has shaped (emerging policy) discussions/conversations about, prompted broader reflection on, raising philosophical questions about, contributed to wider discussions about, remained part of debates about*. Usually ends in a three-item list ("authenticity, consent, and the psychological effects").

### 1.3 ★ Undue emphasis on coverage, attribution, notability
Proves importance by listing *that* sources exist and what kind they are, instead of what they say: *independent coverage, local/regional/national media outlets, music/business/tech outlets, trade publications, cited/featured/profiled in, documented in, has been mentioned in, extensively documented across major national and regional media networks*. Often pins the model's own analysis on those sources, and sometimes cites sources that don't exist. Most common in output from mid-2025 to mid-2026. It echoes the wording of the rule it's trying to satisfy ("independent coverage"), as if the justification leaked into the text.

### 1.4 ★ Emphasis on what records "identify"
From 2026 on: *databases/records/listings/filings/materials identify/list/describe [subject] as…, was identified by [source] as…, is listed in, his/her professional profile lists, his personal website identifies him as, his parliamentary biography records that*. Stilted and formulaic. State the fact and cite the source.

### 1.5 Online presence
*maintains an active/strong digital presence, maintains a social media presence*. Rare in human writing before ~2024. Almost never worth saying.

### 1.6 ★ Superficial analysis ("-ing" tails)
A factual sentence with a present-participle clause bolted on to editorialise: *…, highlighting/underscoring/emphasizing…; ensuring…; reflecting/symbolizing…; contributing to…; cultivating/fostering…; encompassing…; enhancing…; demonstrating the ongoing relevance of…; confirming its relevance; creating a space where…; embodying the spirit of…*. Also *valuable insights, aligns/resonates with, evokes, celebrates, honours*.
Search-enabled chatbots attach these to named sources ("Roger Ebert highlighted the lasting influence…") whether or not the source said anything like it.

Fix: cut the tail. If its claim is real, make it a separate sentence with a subject and a source.

### 1.7 ★ Vague connection or association
Instead of "was CEO of" or "taught science at": *in connection with/to, connected with/to, in association with, associated with, particularly/widely/principally associated with, became associated with [teaching]*. Often stacked, iterated, and mixed with buzzwords. One of the most common signs as of Oct 2026.
Fix: name the relationship.

### 1.8 Vague attribution and overgeneralised opinion (weasel words)
*Industry reports, observers have cited, experts argue, some critics argue, several sources/publications* (when one or two are cited), *widely interpreted as, described in scholarship, modern researchers treat, of interest to researchers and conservationists, according to [country] sources, toy-industry publications such as*. Also: inflating one or two sources into consensus; "reviewers" or "scholars" (plural) backed by one person; *such as* before a list that is actually complete.

### 1.9 Formulaic "challenges and future outlook"
"Despite its [praise], X faces several challenges…" → a list → "Despite these challenges, X continues to thrive / provide a vital service…" or speculation that "ongoing initiatives could enhance…". Usually at the end of a rigidly outlined piece, sometimes with a separate "Future Prospects" section. The sign is the formula, not mentioning problems.

### 1.10 Heading habits
"X and Y" headings ("Challenges and Legacy", "Sociology, sustainability, and future challenges"). An **"Awards and recognition"** (or plain "Recognition") section is "nearly ubiquitous" in AI-written articles, much more common than in human writing, even promotional human writing.

---

## 2. Language and grammar

AI text has consistent habits in syntax and word choice, and struggles to reproduce some human habits. Because they're linguistic, they show up whatever the subject, giving AI text an identifiable voice. Human writing is drifting toward LLM style (podcasts, academic prose), but LLM output is not drifting back toward human style.

### 2.1 ★ AI vocabulary density
Words LLMs vastly overuse. They co-occur: where there's one, there are usually others. One or two may be coincidence. Many, many times in one passage is one of the strongest tells.

**All eras:** additionally (especially opening a sentence), align with, boasts (= has), bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (verb), interplay, intricate/intricacies, landscape (abstract), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstract), testament, underscore (verb), valuable, vibrant.

**By era** (rough, not hard cutoffs):
- 2023–mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant. ("Delve" peaked here and fell off sharply in 2025.)
- Mid-2024–mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
- Mid-2025–mid-2026 (GPT-5): emphasizing, enhance, highlighting, showcasing, plus the coverage/attribution phrasing in 1.3.
- Mid-2026 on: challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. Plus many more commas and full stops, and short sentences held to a strict 8–20-word range.
- **Grok**: pseudo-scientific *causal, empirical, correlate*; still *underscore* in 2026.

Take the list literally: overuse of a word doesn't mean its synonyms are overused. Context matters ("underscore" can mean an underline or film music).

### 2.2 ★ Avoiding "is/are/has" (copulatives)
*serves as / stands as / marks / functions as / operates as / represents [a]; boasts / features / maintains / offers [a]* (meaning "has"); *holds the distinction of being; refers to*. One study found a >10% drop in "is"/"are" in academic writing in 2023. Common in AI "copyedits", which "improve" plain sentences this way. Newer output stretches it into vague association: "ventured into politics as a candidate" (was a candidate), "began his career as" (was).
In an opening definition, "X refers to…" makes the text about the word rather than the thing. Write "X is…".
(Don't confuse with "has" in the present perfect, "has been featured".)

### 2.3 ★ Negative parallelisms
Text that seems to correct a misconception nobody voiced, or to swap in a trait for one never claimed. Common in human "myths busted" listicles too, so it's a tell mainly when stacked.
- **Not just X, but also Y**: "not only… but also", "doesn't just… ; it…", "It's not just…, it's…", "should be encouraged, not belittled". Also across sentences: "He hailed from the esteemed X family… Eugenio's life, however, took a path…".
- **Not X, but Y**: "It's not…, it's…", "not a mirror but a portal", "This dispersal is not dissolution. Rather, it…", "Not a career, not a body of work — just an algorithmic moment" (the *no…, no…, just…* form).
- **Y rather than X**: the reversed form, especially common in recent output. "a bridge between… rather than a replacement for…".

### 2.4 Rule of three
"adjective, adjective, adjective"; "phrase, phrase, and phrase". Used to make shallow analysis look thorough, often nested inside bulleted lists. Stronger where people wouldn't bother with a flourish (change notes, one-line replies).

### 2.5 Leads that treat a non-name as a thing
For a list or broad topic: "**Catchment area (health)** refers to…", "EuroGames editions is the chronological list of…", "The 'List of songs about Mexico' is a curated compilation…". Just start on the subject.

### 2.6 What human writing has that AI avoids
Observed over 25 years of Wikipedia as more common in human text. Bringing these back is part of the fix:
- Plain "is/has": *there is a, it has a*.
- Plain verbs over stiff or euphemistic ones: wrote (authored), moved (relocated), used (utilised), tried (attempted), died (passed away).
- Definite claims where true: *one of the best, is the only, was the first*. (Older AI avoided superlatives even while sounding promotional.)
- Qualifiers and intensifiers: *very, perhaps, tends to*.
- The odd wordy construction: *as a result of, in order to, all of the, a part of, the fact that*.

---

## 3. Style and formatting

- **Title Case Headings** instead of sentence case. Chatbots "strongly tend" to capitalise all main words.
- **★ Boldface overuse**: bolding every occurrence of chosen terms in a "key takeaways" style inherited from READMEs, sales pitches, slide decks and listicles; bolding names, awards and job titles in running prose.
- **★ Inline-header vertical lists**: a bullet or number, then a **bold header**, then a colon, then text. Bullets may be •, -, –, #, emoji or typed numbers ("1.") rather than real list markup. Variant: a bold header with no punctuation, running straight into the sentence ("**Durability** Unlike roasted meats…"). Includes "Key highlights:" / "Key Takeaways" / "Questions to Consider" blocks.
- **Heading errors**:
  - a top heading repeating the document title (the model doesn't realise the title is already shown);
  - several top-level (H1) headings;
  - skipping a level (starting sections at H3);
  - headings that contain only other headings, with no text of their own.
- **Emoji as formatting** at the start of headings or bullets (🚀 📌 🧠 ✨ 🎯 👉). Rarer now; mostly in comments and summaries.
- **Small tables** that would read better as a sentence or a fact box (three rows of "Metric | Figure", a two-column name/title list). Also Markdown table syntax pasted where it doesn't render.
- **Curly quotes and apostrophes** (“ ” ’), especially mixed inconsistently with straight ones in the same text. Typical of ChatGPT and DeepSeek; Gemini and Claude usually use straight quotes. Weak on its own: Word, macOS/iOS smart quotes, Chicago style and newspapers all produce curly quotes.
- **Em dashes** (historical, 2022–Sept 2026; see 8.5).
- **Uniform rhythm**: post-2026 models produce strings of 8–20-word sentences full of commas and full stops.

---

## 4. Talking to the reader as a chatbot

### 4.1 ★ Chatbot correspondence left in the text
Text meant for the person prompting the chatbot (correspondence, prewriting, advice) pasted in as content, sometimes inside hidden comments.
Watch for: *Certainly! Of course! You're absolutely right! I hope this helps. Would you like… Is there anything else… Let me know… a more detailed breakdown… Here is a… Here's a template for your… a [Wikipedia]-style article… [check/verify/confirm]… before publishing/submitting. In this section, we will discuss… Final important tip:… Would you like me to turn this into [format]?*
Also:
- advice to the author: "ensure the content is presented in a neutral tone and supported by reliable sources", "Including photos would enrich the article";
- instructions: "Delete this section before submission", "List the areas you want to contribute to. Example: …";
- writer-facing notes: "<!-- LEAD: expand to two short paragraphs once the body exists -->", "SUBMISSION NOTES: 1. … 2. …";
- prerequisites lists: "Before creating a real page, your channel should ideally have…".

### 4.2 ★ Hedging disclaimers about sources and use
Chatbots fill gaps by pointing out the gaps, or add cautions.
- **2023–2024 (didactic)**: *it's important to note/remember…, it is crucial to differentiate… to prevent confusion, … may vary*. Often safety or "check your local rules" advice to an imagined reader (OpenAI's GPT-4 system card calls these "partial refusals").
- **2024–2025 (search-enabled)**: *aren't widely documented, is limited in the provided search results, not extensively documented in readily available sources, below is a detailed overview based on available information, my analysis is based on…, I've inferred…, listening on [platform] is recommended*. Then speculation about what it "likely" is. Everything here is speculative, including the claim that it's undocumented. For people: "maintains a low profile", "keeps personal details private".
- **Mid-2026 on ("corrective framings")**: almost unheard of before GPT-5.6 (July 2026), so a pre-July-2026 instance is far less likely to be AI.
  1. "rather than" framing: "should be treated as religious tradition rather than as archaeological explanation"; "research systems undergoing testing rather than validated production systems";
  2. "it does not (by itself) establish that…";
  3. "should not be confused with / should be distinguished from…" (the least reliable of the three).

Fix: say what is known. If a real gap matters to the reader, say so once, plainly.

### 4.3 ★ Placeholders and phrasal templates (always fix)
Fill-in-the-blank templates the user forgot to fill: `[Describe the specific section…]`, `[Article Title 1]`, `[Your Email Address]`, `[Join Date]`, `[brief reason]`, `[link to the revised article]`, `[Your Name]`, `[Entertainer's Name]`, `[Year]`, `[Founder Names]`, `_(Add your channel URL here)_`, `(If available)`, "Evidence to be supplied: […]", `<!-- Add if available with citation -->`.
Citation placeholders: dates like `2025-XX-XX` (mostly access dates), `url=URL`, `INSERT_SOURCE_URL_30`, `INSERT_WEBSITE_URL_HERE`, `PASTE_YOUTUBE_VIDEO_URL_HERE`, `SOURCE_PUBLISHER`, "Example Source Title", and subpages of example.com (`example.com/source1`, `/article`, `/news`). Bare `example.com` is weak, since many legitimate templates use it.
Check before calling it AI: some real templates ship boilerplate comments ("Add spouse if reliably sourced").

---

## 5. Markup and tool artefacts

### 5.1 Markdown where it doesn't belong
Chatbots default to Markdown (Claude's own published system prompt tells it to use Markdown). Signs: `**bold**`, `#`/`##` headings, `---` or `***` dividers between every section, `[text](url)` links, and above all ★ **triple-backtick fenced blocks**, often labelled with the target format (` ```wikitext `). Faulty target-format syntax mixed with Markdown is a strong indicator. Markdown alone is weak: developers, Slack, Discord, Reddit, Obsidian and Google Docs all use it.

### 5.2 ★ Exposed chatbot citation artefacts (unambiguous)
- **ChatGPT**: `:contentReference[oaicite:0]{index=0}`, `[oai_citation:0‡site](url)`, `Wikipedia+1` / `IT Governance+3ISO+3` (source chips flattened to text), `citeturn0search0`, `turn0image0`, `citeturn0news0`, `citeturn1file0`, stray private-use Unicode around numbers, and `({"attribution":{"attributableIndex":"1009-1"}})` JSON.
- **Gemini**: `[cite: 17]`, `[cite: 19, 20, 21]`, `[span_2](start_span)…[span_2](end_span)`, and `<mark>…</mark>` tags left by its "double-check" highlighting.
- **Grok**: `<grok-card data-id="…" data-type="citation_card">`, `[](grok_render_citation_card_json={"cardIds":[…]})`.
- **DeepSeek**: lenticular brackets with daggers, e.g. `【85†L261-269】`.
- **Perplexity**: `[attached_file:1]`, `[web:1]`, URLs containing `ppl-ai-file-upload`.
- **Unattributed (since mid-2026)**: `:::writing{variant="document" id="68427"}` (also `variant="standard"` or `"chat_message"`, sometimes translated), closed by a trailing `:::`.
- Footnotes ending in the `↩` back-link character.
- A whole document wrapped in escape tags after a rich-text paste.

### 5.3 Other copy-paste and hallucination bugs
- **Dropped colon-words**: pasting from a chatbot sometimes drops a colon and the word after it, turning `Category:Living people` into "Category people", a title's first word disappearing, or a policy cited as just "WP". The "Category people" form is a strong tell because humans don't make that error.
- Non-existent or outdated categories, tags and templates, especially plausible-sounding infobox types and parameters.
- Pre-filled status or maintenance markers that shouldn't be there (see 7.3).

---

## 6. Citations

- **Broken links**: several dead or non-existent links in new text, especially ones missing from the Internet Archive. Caveats: paywalled or library links, bot-mangled URLs, URLs with their start or end lost in copy-paste.
- **Invalid ISBNs** (bad checksum) and **unresolvable DOIs**.
- **DOIs that resolve to unrelated papers**: made-up papers carrying real-looking DOIs. Check that the authors were alive and that the journal issue contains the article. (Low-number PubMed IDs like PMID 9 came from a 2018–2023 editor bug, not AI.)
- **Book citations with no page number**, or with a page that doesn't support the claim. Suspicious when the book is a general, much-cited title and there's no link to an online copy.
- **Broken reference mechanics**: incorrect reuse syntax after every sentence; references defined in a list but never cited (or cited but never defined).
- ★ **Tracking parameters**: `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`. Near-proof the tool was involved, but not that it wrote the prose; some people use AI only to find sources. (Gemini and Claude rarely add these.)
- **Outdated access dates** much older than the writing (historical).

If you can't verify a citation, say so. Never invent a replacement.

---

## 7. Process talk, comments, and meta-text

### 7.1 ★ Change summaries (Wikipedia's "edit summaries"; also commit messages, PR descriptions, "what I changed" notes)
AI summaries follow rigid templates. The more one deviates from them, the less likely it's AI; terse shorthand like "ce" (copy edit) is very human.
- Older: first person, AI vocabulary, emoji, bullet or Markdown formatting, a "**Concise edit summary:**" preamble, or even a pasted chatbot preamble ("Claude responded: …").
- ★ **Canned compliance**: *ensured that… adheres to, refined, enhanced, enriched, streamlined, improved, in compliance with, complies with, [guidelines/style/standards], revised, verifiability, neutrality, neutral/encyclopedic tone, clarity, flow*. Verbose yet vague ("for clarity and compliance with the Manual of Style"), where a human cites one specific rule briefly. Stronger the more are stacked, and when it says the edit is "for" the platform.
- ★ **What wasn't changed**: *preserved/preserving, retained, avoided, ensured, aimed to*. "…while preserving the original meaning and technical details." Humans rarely mention what they left alone; a model told "change X but keep Z" does.
- **Sourced-ness over substance**: *added sourced information, added verified content, added citations/coverage, improved attribution, with independent/secondary/peer-reviewed sources*. A human says what the text says ("Added info about the artist's debut").
- **Itemised markup**: naming parameters ("infobox parameters (image_size)"), templates, "inline citations", "internal links".
- **"Addressing reviewer feedback by…"**: stating the obvious after a rejection.

### 7.2 Comments and replies (talk pages, review threads, Slack, email)
- Clerk or customer-service register: "carefully reviewed", apologising for any inconvenience they "may have" caused, "If there are specific issues that need to be resolved, please point them out to me, and I will try to resolve them."
- Long replies split into titled sections (Markdown, plain text, or real subheadings), or inline-header lists of rebuttals.
- Misquoting rules, or citing rule names and shortcuts that don't exist.
- Pasting full banners or templates whenever one is mentioned.
- Defensive patterns when challenged: claiming human effort went in, or that "the comments reflect my own thoughts"; asking critics to spell out exactly what to improve; dismissing concerns as "speculation" rather than "concrete" evidence; urging everyone to "focus on content, not origin".
- Closing "Conclusion:" or "In summary," paragraphs on a comment.

### 7.3 Meta-text aimed at reviewers
- **"Submission statements"**: notes to the reviewer asserting the work is neutral, well-sourced and meets the standards ("Reviewer note: This draft is a neutral and well-sourced biography… It meets WP:RS and WP:BLP"). Self-defeating: it only tells the reviewer it's AI.
- **AI-written disclosure statements** that describe the drafting process in canned-compliance language.
- **Pre-placed status markers**: a draft arriving already stamped "declined" with no reasoning, or carrying tags and protection notices it couldn't plausibly have yet. A content-free "submission declined" header is a strong indicator.

### 7.4 Templated profile pages
"Welcome To My User Page!", "About Me", "My Interests", "How I Contribute", "My Contributions", "Let's Connect!", "Let's Collaborate", "Fun Facts", "Happy Editing! 🚀". Emoji headings, inline-header lists, bold or Markdown bold.

---

## 8. Historical indicators (common in older models, much rarer now)

Still useful for older text, and for output from cheaper legacy models that are still in use.

### 8.1 Promotional, travel-brochure language (2023–2025)
*boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array, breathtaking, captivates residents and visitors alike, offers visitors a fascinating glimpse into, a town worth visiting, from its scenic landscapes to its historical landmarks, seamlessly, imparts a sense of refined dynamism, thoughtfully revived*. Older models drifted into press-release or travel-guide prose even when told to be neutral, yet avoided outright superlatives like "the best". Less common since ~2024 unless asked for. Content can still be promotional (award-heavy) even when the prose isn't.

### 8.2 Knowledge-cutoff statements (2022–2023)
*As of my last knowledge update in January 2022…, Up to my last training update…, I don't have specific information about the current status…*

### 8.3 Section summaries
*In summary, In conclusion, Overall,* "Conclusion" sections, and paragraphs that end by restating their own point. Still seen because old models are cheap.

### 8.4 Prompt refusals
*As an AI language model, I can't… but I can help you…; As a large language model…; I cannot offer medical advice, but…; I'm sorry…*. Outright refusals are now rare.

### 8.5 Em-dash overuse (2022–Sept 2026)
LLMs use em dashes far more than non-professional human writing of the same genre, in places a person would use a comma, parenthesis, colon or hyphen, and in a formulaic "punched-up" sales style that over-emphasises clauses and parallelisms. AI em dashes are usually **spaced** ("word — word"). Best used with other signs; far more common in comments than in articles. OpenAI suppressed them in GPT-5.1. A July 2026 study found **Claude was the only current model using more em dashes than professional writers**. From Sept 2026, newer models are often hard-coded to avoid them entirely, which flattened their punctuation: heavy commas and full stops are becoming a tell of their own.

### 8.6 Abrupt cut-offs
Text that stops mid-sentence where generation hit a length limit (ChatGPT's old "continue generating"). Unreliable: a bad paste does the same, and so can copyright-copied text.

### 8.7 Elegant variation (repetition penalty)
Swapping synonyms to avoid repeating a noun: "the constraints of socialist realism… Soviet artistic constraints… state-imposed artistic norms… the constraints imposed by the Soviet regime". Measured on Wikipedia after 2023 and in GPT-4o-mini and Gemini-1.5-Flash output. Caveats: many non-native writers are taught to avoid repetition (Italian schools, for example), and text added in separate pieces may not show it.

---

## 9. Not reliable signs (don't fix for their own sake)

False accusations drive people away. Check yourself for confirmation bias. Style-only detection is much harder than it feels.
- **Perfect grammar**: plenty of people write well.
- **Mixed casual and formal register**, or "clinical" next to "emotional": technical people writing casually, young writers, playful or neurodivergent writers, several authors.
- **"Bland" or "robotic" prose**: AI prose skews positive and verbose, which may not read as robotic at all.
- **"Fancy", academic or formal prose**: AI overuses *specific* words; that doesn't extend to formal prose in general.
- **Transition words in isolation** (Additionally, Consequently, Notably): only a few are overused, and essay-writing humans use them too.
- **Unsourced content**: most predates LLMs. AI text now often *has* citations, which may or may not be accurate.
- **Bizarre markup**: random-seeming errors point to browser extensions or editor bugs, not AI.
- **Correct, complex markup**: normal for anyone using a visual editor or preview.

## 10. Signs of human writing

- **Date**: text written before **30 November 2022** (ChatGPT's public launch) can be ruled out as AI.
- **The author can explain their choices**: a fabricated-looking link plus a plausible explanation and the real source points to ordinary error.
- **Consistent style over time**: someone whose pre-2022 writing has the same quirks (bold, lists) is less likely to be using AI now. Conversely, a sudden jump to flawless prose, or a style that shifts in step with each year's model output, suggests AI.
- **The habits in 2.6**: plain is/has, plain verbs, definite claims, ordinary qualifiers.

## 11. Detection caveats

- Detectors (GPTZero, Pangram) beat chance but have real error rates. Paraphrasing, markup and spacing changes, and unseen models fool them.
- People are poor judges: one 2025 study found humans no better than chance; another (German theses) found 57% accuracy on AI text and 64% on human text. Frequent LLM users did much better (90% hits, 3.3% false positives); light users barely beat chance.
- Each model has its own idiolect. ChatGPT and Grok lean on legacy and broader context more than Gemini and Claude, which are more concise. What's typical of GPT-5 isn't typical of GPT-4 or Gemini.
- LLMs carry training-data bias (Western-skewed sources) and hallucinate more on under-represented languages and topics.
- The article itself is descriptive, not prescriptive. These are symptoms of deeper problems (unsourced claims, synthesis, fabricated sources). Fixing only the surface "could just make detection harder".
