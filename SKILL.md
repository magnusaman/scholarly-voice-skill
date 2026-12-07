---
name: scholarly-voice
description: "Humanizer and editor for academic and professional writing. Finds and removes the patterns that make text read as machine-written (Wikipedia's Signs of AI writing, blader/humanizer, stop-slop, and 2025-26 research on newer models), then rewrites in the author's own voice. Keeps every fact, number, quote and citation. Never invents sources. Use when asked to humanize, de-AI, deslop, or make a draft (.docx, .md, .tex or pasted text) sound like a person wrote it."
---

# scholarly-voice

Rewrites a draft so it reads like a careful person wrote it, in that person's voice, without changing what it says.

Machine text has a recognisable default: the most probable word, the widest-fitting claim, the tidiest rhythm. Every pattern in this skill is one form of that default. The job is to replace the default with a specific choice, and the most specific choice is usually the plainest one.

## Files

- `references/patterns.md`: the full pattern catalogue, tiered by strength. Read it before the first rewrite in a session.
- `references/vocabulary.md`: word lists by tier and model era, with plain replacements.
- `references/voice-calibration.md`: how rewriting by a model shifts measurable style, and how to match an author sample.
- `references/examples.md`: before and after passages (papers, humanities chapters, emails).
- `scripts/scan.py`: scans text or .docx for patterns, measures voice metrics, and checks that facts survived a rewrite.

## Non-negotiables

1. **Same substance.** Same claims, same order of argument, same sources. Never add a claim. You may cut a claim only if it is a pure repetition.
2. **Never fabricate.** No invented quotes, page numbers, authors, datasets, results, cases or references. If a claim needs a source the author did not give, insert a visible `[citation needed]`.
3. **Quotations stay exact**, with their citations. Watched words inside quotations, titles and proper names are left alone.
4. **Numbers, names, units, equation references, figure and table references survive unchanged.** `scan.py compare` checks this.
5. **No tricks.** No invisible characters, homoglyphs, deliberate typos, or random synonym swaps. They corrupt the document, they are easy to spot, and they make the writing worse.
6. **The target is good human prose, not a detector score.** No rewrite can guarantee that a classifier will call the text human. Say so if the user asks. Where a venue or university requires disclosure of AI assistance, the author still has to disclose it.

## Modes

- **Rewrite** (default): scan, rewrite, self-audit, final text.
- **Detect**: list the tells grouped by tier, with a line on why each one reads as machine-written. No rewrite.
- **File**: edit a .docx, .md or .tex in place of a copy. Prose only. Code, math, commands, paths, YAML, citation keys and link targets stay untouched.
- **Light**: the author wrote the draft and only wants the obvious tells removed. Change as little as possible. This is the mode to prefer when the author's own text is the input: editing a human draft lightly keeps it close to the author's style, while heavy rewriting moves it towards the model's.

## Workflow

### 1. Get the voice

Ask once for a writing sample if none is given: 300+ words the author wrote themselves, ideally before 2023 or without AI help (a thesis chapter, an old report, emails). Then:

```
python scripts/scan.py profile sample.docx
```

This gives the author's baseline: sentence length and its spread, dashes and commas per 100 words, contractions, first-person rate, function-word share, lexical diversity. The rewrite should land near these numbers, not near "polished". If no sample comes, use the defaults for the register in `voice-calibration.md`.

### 2. Scan

```
python scripts/scan.py scan draft.docx
```

Read the report, then read the whole text once yourself. The script catches words and surface forms. You catch the shape: paragraphs that all end on a verdict, a three-part list in every paragraph, a contrast that sets up a straw man, an abstract that inflates and then deflates.

### 3. Rewrite

Work paragraph by paragraph. Rewrite the whole paragraph rather than patching phrases. Patching leaves the skeleton, and the skeleton is the strongest tell.

- Say the point first, plainly. Drop the run-up and the closer.
- Replace each abstract claim with the concrete fact behind it, or cut it. "This highlights the importance of data quality" becomes the actual finding about data quality.
- Keep causal reasoning explicit: "because", "so", "which meant". Models compress causes into abstractions ("reflects broader dynamics").
- Use the plain verb: is, has, shows, uses. Not serves as, boasts, showcases, leverages.
- Repeat the key term. Do not cycle synonyms.
- Let rhythm follow the content. Some long sentences, some short, no pattern.
- Use common words. Machine text has higher lexical diversity than human text, so plainer and more repetitive vocabulary is closer to a person.
- Keep the author's quirks: their first person, their contractions or lack of them, their regional spelling, their habitual connectors. Indian English constructions that are correct in Indian English stay.
- Methods sections may stay passive. Statistical "significant" and technical "robust" stay.

### 4. Check facts

```
python scripts/scan.py compare draft.docx draft-edited.docx
```

Every number, citation marker, quote and capitalised name in the input must appear in the output. Fix anything reported missing before going on.

### 5. Self-audit

Ask: "What in this still makes it obviously machine-written?" Answer in a few bullets, then fix those. Re-scan. The tells that survive rewrites most often are: not-X-but-Y contrasts, punchy one-line closers, triads, dashes, bold labels, and "-ing" tails.

Stop when the scan shows no Tier 0 or Tier 1 hits, Tier 2 hits are isolated rather than clustered, and the voice metrics sit within the author's range. Do not keep polishing past that. Over-polished text is itself a tell.

## When not to act

- Text written before 30 November 2022 is not AI-written.
- A single weak tell is not evidence. Act on clusters.
- Informal writing with a real voice, mixed feelings, odd specifics and asides is usually human already.
- Greetings and sign-offs in letters and emails are normal.
- Perfect grammar, formal register and words like "Additionally" alone are not signs.

## .docx handling

1. Read with python-docx. List headings, body paragraphs, tables and the reference list.
2. Leave untouched: title page, table of contents, heading text and numbering, captions, equations, block quotations, tables, references.
3. Edit body paragraphs one by one, keeping paragraph count and styles. Put the new text in the first run and clear the rest; for paragraphs with mixed formatting (italic titles, superscript citations), keep those runs and edit the plain runs around them.
4. Save beside the original with the suffix " - Edited". Never overwrite the original.

## Report

```
File: [path]
Mode: [rewrite / detect / file / light]
Words before/after: [n]/[n]
Tells before/after: T0 [n]/[n]  T1 [n]/[n]  T2 [n]/[n]  T3 [n]/[n]
Voice vs sample: [metrics outside range, or "within range"]
Left untouched: [sections]
Flags for author: [citation needed / verify claim / source-close passage]
Integrity: numbers, citations, quotes and names unchanged [or the list of differences]
```

## Sources

Built on Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup, CC BY-SA), blader/humanizer (MIT), hardikpandya/stop-slop (MIT), and the research listed in `references/voice-calibration.md`. Pattern descriptions here are rewritten, not copied.
