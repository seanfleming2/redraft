#!/usr/bin/env python3
"""First-pass scanner for word- and punctuation-level AI-writing tells.

Usage: scan.py [--all] [file ...]   (reads stdin if no files;
       --all also lists every em dash and curly quote, not just their counts)

Catches only mechanical patterns. Structural tells (inflated significance,
formulaic conclusions, rule of three) still need a human read against
references/patterns.md. Hits are prompts to look, not verdicts.
"""
import re
import sys
from collections import Counter



PATTERNS = {
    "ai-vocab": [
        r"additionally", r"align(?:s|ed)? with", r"boasts?", r"bolster(?:ed|s)?", r"crucial",
        r"deep dive", r"delv(?:e|es|ed|ing)", r"emphasi[sz]ing", r"enduring", r"enhanc(?:e|es|ed|ing)",
        r"foster(?:s|ed|ing)?", r"garner(?:s|ed)?", r"highlight(?:s|ed|ing)?", r"interplay",
        r"intricac(?:y|ies)", r"intricate", r"landscape", r"meticulous(?:ly)?", r"pivotal",
        r"robust", r"showcas(?:e|es|ed|ing)", r"tapestry", r"testament", r"underscor(?:e|es|ed|ing)",
        r"valuable", r"vibrant", r"multifaceted", r"leverag(?:e|es|ed|ing)", r"seamless(?:ly)?",
        r"nestled", r"in the heart of", r"groundbreaking", r"renowned", r"diverse array",
        r"commitment to", r"exemplif(?:y|ies)", r"profound", r"realm", r"navigat(?:e|ing) the",
        r"quietly", r"universally", r"dependable", r"breathtaking", r"captivates?",
        r"natural beauty", r"rich (?:cultural )?heritage", r"causal", r"empirical",
    ],
    "inflated-significance": [
        r"(?:serves|stands|functions|operates) as", r"is a (?:testament|reminder)",
        r"(?:crucial|pivotal|vital|significant|key) (?:role|moment)", r"reflects? (?:a )?broader",
        r"setting the stage", r"marks? a (?:shift|turning point)", r"key turning point",
        r"evolving landscape", r"focal point", r"indelible mark", r"deeply rooted",
        r"forms part of the wider", r"(?:shaped|shaping) (?:the )?(?:conversations?|discussions?|debates?)",
        r"enduring legacy", r"lasting (?:impact|legacy)", r"solidify its role", r"(?:the )?wider history",
        r"contributes? to the broader", r"transformative power", r"generated debate",
        r"prompted broader reflection", r"(?:wider|broader|policy) discussions",
    ],
    "coverage-talk": [
        r"independent coverage", r"media outlets", r"trade publications",
        r"(?:featured|profiled|cited) in", r"(?:digital|social media|online) presence",
        r"(?:identif(?:y|ies)|lists?) (?:him|her|them|it) as", r"(?:records|biography|profile) (?:records|lists) that",
        r"(?:has been )?(?:extensively )?documented (?:in|across)", r"awards and recognition",
    ],
    "vague-association": [r"(?:associated|connected) (?:with|to)", r"in (?:connection|association) (?:with|to)",
                          r"ventured into", r"began (?:his|her|their) career as"],
    "weasel": [
        r"experts (?:argue|say|note|believe)", r"observers (?:have )?(?:noted|cited|say)",
        r"(?:some )?critics argue", r"industry reports", r"several (?:sources|publications)",
        r"widely (?:interpreted|regarded|considered)", r"described in scholarship",
        r"(?:modern )?researchers (?:treat|note|argue)", r"according to \w+ sources",
    ],
    "negative-parallelism": [
        r"not (?:only|just|merely) [^.]{1,60}?\bbut\b", r"(?:it|this|that)(?:'s| is) not (?:just )?[^.]{1,40}?[,;—–-] ?(?:it|this|that)(?:'s| is)",
        r"rather than",
    ],
    "challenges-formula": [r"despite (?:its|these|this|the) [^.]{0,40}challenges", r"faces? (?:several|many|numerous) challenges", r"future (?:outlook|prospects)"],
    "chatbot-chatter": [
        r"certainly!", r"of course!", r"great question", r"you're absolutely right", r"i hope this helps",
        r"let me know if", r"is there anything else", r"would you like (?:me )?to", r"here(?:'s| is) (?:a|the) (?:more )?detailed",
        r"in this section,? we will", r"as an ai", r"as a large language model", r"as of my last (?:knowledge|training) update",
        r"here(?:'s| is) a template", r"final important tip", r"delete this section before",
        r"before (?:publishing|submitting|submission)", r"would you like me to turn this",
        r"i apologi[sz]e for any inconvenience", r"carefully reviewed",
        r"please point them out", r"wikipedia-style",
    ],
    "hedging": [
        r"it(?:'s| is) (?:important|crucial|worth) (?:to )?not(?:e|ing)", r"it(?:'s| is) important to remember",
        r"(?:specific )?details are (?:limited|scarce)", r"not widely (?:available|documented|disclosed|known)",
        r"based on (?:the )?available information", r"in the (?:provided|available) (?:sources|search results)",
        r"does not (?:by itself )?establish", r"should not be confused with", r"maintains a low profile",
        r"should be (?:treated|presented|understood) as", r"should be distinguished from",
        r"keeps? (?:personal|private) details private", r"not extensively documented",
        r"my analysis is based on", r"i've inferred", r"may vary",
    ],
    "closing-summary": [r"^\s*in (?:summary|conclusion)", r"^\s*overall,", r"^#+\s*conclusion"],
    "process-talk": [
        r"(?:ensur(?:e|ed|ing)|compliance|complies) (?:with |that )?[^.]{0,40}(?:adhere|guideline|standard|manual of style|style guide)",
        r"for (?:improved |better )?(?:clarity|flow|readability)(?:,| and)", r"while (?:preserving|retaining|maintaining) the original",
        r"streamlined", r"refined (?:the )?(?:wording|language|tone)",
        r"(?:preserv|retain)(?:ed|ing) (?:the )?(?:existing|original)", r"added (?:sourced|verified) (?:information|content|section)",
        r"improved (?:attribution|sourcing|neutrality)", r"address(?:ed|ing) reviewer feedback",
        r"(?:neutral|encyclopedic) tone", r"concise edit summary",
    ],
    "stiff-word": [r"utili[sz](?:e|es|ed|ing|ation)", r"commenc(?:e|es|ed|ing)", r"facilitat(?:e|es|ed|ing)", r"endeavou?r", r"passed away", r"relocated", r"authored", r"holds the distinction of"],
}

RAW = {
    "placeholder": (
        r"\[(?:your|insert|add|describe|article title|year|name|link|founder|brief|join date|date|entertainer|award)[^\]]*\]"
        r"|\b\d{4}-x{2}-x{2}\b|\bINSERT_\w+|\bPASTE_\w+_HERE\b|\bSOURCE_PUBLISHER\b|example\.com/\w+"
        r"|\((?:add [^)]*here|if available)\)|url\s*=\s*URL\b|Example Source Title"
    ),
    "tool-artefact": (
        r"contentReference\[oaicite|oai_citation|\bcite(?:turn\d+(?:search|news|file|image)\d+)|turn0(?:search|image)\d+"
        r"|attributableIndex|\[cite: ?\d+(?:, ?\d+)*\]|\[span_\d+\]\((?:start|end)_span\)|</?mark>"
        r"|grok[-_](?:card|render_citation_card_json)|【\d+†L\d+(?:-L?\d+)?】|\[(?:attached_file|web):\d+\]"
        r"|ppl-ai-file-upload|:::writing\{|writing\{variant=|↩|\b[A-Za-z][\w ]{0,14}\+\d(?:[A-Za-z][\w ]{0,14}\+\d)*(?=\s*[.)])"
    ),
    "utm-tracking": r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com",
    "markdown-fence": r"^```",
    "em-dash": r"—",
    "bold-label": r"^\s*(?:[-*•–]|\d+\.)\s+\*\*[^*]+\*\*",
    "emoji-heading": r"^\s*(?:#+|[-*•])?\s*[\U0001F300-\U0001FAFF☀-➿]",
    "curly-quote": r"[“”‘’]",
}


def compile_all():
    out = []
    for cat, pats in PATTERNS.items():
        for p in pats:
            rx = (r"\b" if p[0].isalpha() else "") + p + (r"\b" if p[-1].isalnum() or p[-1] in "?)" else "")
            out.append((cat, re.compile(rx, re.I | re.M)))
    for cat, p in RAW.items():
        out.append((cat, re.compile(p, re.I | re.M)))
    return out


def title_case_headings(text):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*#{1,6}\s+(.+)$", line)
        if not m:
            continue
        words = [w for w in re.findall(r"[A-Za-z][\w'-]*", m.group(1))[1:] if len(w) > 3]
        if len(words) >= 2 and all(w[0].isupper() for w in words):
            hits.append((i, m.group(1).strip()))
    return hits


COUNT_ONLY = {"curly-quote", "em-dash"}  # too frequent to list line by line unless --all


def scan(name, text, show_all=False):
    lines = text.splitlines()
    starts = [0]
    for ln in lines:
        starts.append(starts[-1] + len(ln) + 1)
    hits = []
    for cat, rx in compile_all():
        for m in rx.finditer(text):
            lineno = next(i for i, s in enumerate(starts) if s > m.start())
            hits.append((lineno, cat, m.group(0)))
    for lineno, h in title_case_headings(text):
        hits.append((lineno, "title-case-heading", h))
    hits.sort()

    words = max(len(re.findall(r"\w+", text)), 1)
    counts = Counter(c for _, c, _ in hits)
    print(f"== {name}: {words} words, {len(hits)} hits ({len(hits) * 100 / words:.1f} per 100 words)")
    for cat, n in counts.most_common():
        print(f"   {cat:24} {n}")
    print()
    for lineno, cat, s in hits:
        if cat in COUNT_ONLY and not show_all:
            continue
        print(f"{lineno:5}  {cat:22} {s.strip()[:80]}")
    print()


def main():
    args = [a for a in sys.argv[1:] if a != "--all"]
    show_all = "--all" in sys.argv[1:]
    if args:
        for path in args:
            with open(path, encoding="utf-8") as f:
                scan(path, f.read(), show_all)
    else:
        scan("<stdin>", sys.stdin.read(), show_all)


if __name__ == "__main__":
    main()
