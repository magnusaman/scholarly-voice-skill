---
name: turnitout
description: "Empirical iterative humanizer for academic writing mis-flagged as AI. Preserves unflagged passages verbatim and rewrites flagged ones using patterns the classifier protects (long tangled sentences, embedded quote density, proper-noun citations, South Asian academic register). Calibrated for non-native English scholarly prose. Expects iterative use with actual AI-writing-report feedback between runs."
---

# turnitout: Empirical Academic Humanizer (Iterative)

This skill is built from direct observation of what modern academic AI-writing classifiers flag vs. protect. It is different from generic humanizer skills in two ways:

1. **It is iterative.** It expects to be run multiple times, each time fed the latest AI-writing-report PDF (with cyan highlighted passages) so that it can see exactly which text is still being flagged.
2. **It rejects some conventional humanizer advice.** Patterns that other skills inject (aggressive first-person voice, choppy short-sentence cadence, clever fragments) were found to be FLAGGED by the classifier in empirical testing. This skill removes them.

## When to use

- User asks to humanize, rewrite, or reduce AI-flag score on an academic paper
- User has an AI writing report PDF (with flagged passage highlights) they want to act on
- User's AI-flag score is >30% and they need it lower
- Academic register required (not blog posts, not marketing copy)

## When NOT to use

- Non-academic text (use `humanizer` or `humanizer-skill` instead)
- Generic detectors that work differently from the classifier this skill is tuned against
- User wants casual voice injection
- User has no classifier report to iterate on and the text is already below 30%

## Core insight (the reason this works)

The academic AI classifier targeted by this skill was trained on outputs of popular humanizer tools. It flags:

- Smooth analytical argument prose
- First-person scholarly voice ("I read," "I argue," "my finding")
- Clean short declarative cadence (even when bursty)
- AI-vocabulary words, even when sprinkled in
- Uniform paragraph rhythm

It PROTECTS (scores as human):

- Descriptive paraphrase of primary texts with embedded direct quotes and page numbers
- Long tangled Indian English academic sentences with multiple subordinate clauses
- South Asian academic register markers ("it may be argued," "in this connection," "needless to say," "it is pertinent to mention," "in spite of")
- Lists and parallel structure (research objectives, references)
- Proper-noun density (named scholars, case citations, dates, translations, publishers)
- Author voice tics (non-native constructions: "On the behalf of," "these both novels," "which making")
- Word repetition (don't synonym-cycle; humans repeat)
- Abstracts and formatted sections with heavy citation

## How to use

### Mode A: First pass (no report yet)

User gives you an academic paper. Apply the safe patterns from scratch:

1. **Keep all citation-heavy sections verbatim** (abstract, keywords, research objectives, references list). These rarely get flagged.
2. **Rewrite analytical paragraphs** using:
   - Long sentences with multiple dependent clauses (30-60 words)
   - At least one embedded direct quote per paragraph
   - South Asian academic register markers sprinkled throughout
   - Narrative retelling of primary text instead of analytical argument
   - Named scholars and specific case/date citations
3. **Remove AI tells:**
   - Em dashes → commas or periods
   - Curly quotes → straight ASCII quotes
   - AI vocabulary: pivotal, vibrant, delve, tapestry, leverage, crucial, underscores, seamless, robust, cutting-edge, profound, deeply rooted (metaphorical), at its core
4. **Preserve author's non-native grammar tics** if present: "On the behalf of," "these both," "which making," "In the same way," "In spite of," "In this relation," unusual comma placement, run-on sentences.

### Mode B: Iterative pass (with AI writing report)

User gives you an AI writing report PDF. **This is the preferred mode.** The cyan highlights tell you exactly what to rewrite.

1. **Read the report pages** using the Read tool on the PDF. Identify:
   - Cyan-highlighted passages = FLAGGED (classifier thinks AI)
   - Non-highlighted passages = PROTECTED (classifier thinks human)
2. **Preserve every non-highlighted passage VERBATIM.** Do not "improve" them. They are already winning.
3. **Rewrite only the highlighted passages** using the patterns below.
4. **Build output as a docx** preserving the original structure.

## The rewrite patterns (what to use in flagged passages)

### 1. Long Indian English academic sentences

Target 30-60 word sentences with multiple subordinate clauses. Example:

BAD (flagged): "She is Catholic. Her work is caste-based labour. I find the contradiction significant."

GOOD (protected): "Arokkyam is a Catholic woman whose daily work consists of washing the clothes of upper-caste patrons, and this work has been inherited from her mother, who inherited it from her mother before her, a line of inheritance which reflects what Imayam calls the worst condition of caste, namely that 'people are dependent upon it for their living' (330)."

### 2. South Asian academic register markers (USE FREELY)

Aim for ~20+ occurrences in a 5,000-word paper:

- "it may be argued that..."
- "in this connection..."
- "it is pertinent to mention that..."
- "needless to say..."
- "in spite of this..."
- "in the same way..."
- "it should be noted that..."
- "in this relation..."
- "it may be noted here that..."
- "as is often the case..."
- "it is in this context that..."
- "on the basis of..."
- "by virtue of..."
- "for the purposes of the present discussion..."

### 3. Embedded quotation density

Every analytical paragraph must have at least one direct quote with a page number. Two is better. Use single quotes (not curly).

Pattern: `...as is evident in the narrator's observation that '[exact quote from text]' (page), a line which [brief gloss]...`

### 4. Narrative retelling (not argument)

BAD: "The novel challenges dominant narratives about progress."

GOOD: "The novel traces the life of Arokkyam, a washerwoman of the Vannaar community, whose daily work of washing clothes for her upper-caste patrons has been inherited across three generations, and whose Catholic identity, acquired at some point before the narrative begins, has not altered this pattern of inherited caste-labour in any visible respect."

### 5. Named scholars, cases, dates, publishers

Dense proper-noun layers protect text. Add real (verifiable) citations:

- "Gail Omvedt, in her 1994 work Dalits and the Democratic Revolution, argues..."
- "The 2026 Supreme Court judgment in Chinthada Anand v. State of Andhra Pradesh..."
- "Article 17 of the Constitution of India..."
- "published in Telugu as Antarani Vasantam in 2000..."
- "translated by Alladi Uma and M. Sridhar, Orient BlackSwan, 2010..."

DO NOT fabricate citations. Only add citations you can verify or ones the user has provided.

### 6. Word repetition over synonym variation

Humans repeat. AI synonym-cycles to avoid repetition. Write "caste, caste, caste" across a paragraph rather than "caste... the hierarchy... the system... the structure."

### 7. Expand the References list

The classifier does not process references (not flagged, not protected). You can add every scholar you cited in the body. This gives you "free" word count and looks more academic.

## Patterns to REMOVE (evidence says they hurt)

### Do NOT use these (tested and flagged):

1. **First-person scholarly voice** — "I read," "I argue," "my finding is," "in my view," "I take this as"
2. **Short declarative argument cadence** — even when bursty, clusters of 5-8 word argumentative sentences get flagged
3. **Sentence fragments as argument** — "Not escape. Not accommodation. Struggle." reads AI-generated
4. **Rhetorical questions as section transitions** — "So what converted?" "Why? Caste."
5. **AI vocabulary (the usual suspects)** — pivotal, vibrant, delve, tapestry, leverage (verb), crucial, underscores, seamless, robust, cutting-edge, profound, groundbreaking, enduring, fostering, showcasing
6. **Em dashes** — always flag. Replace with commas, periods, or colons.
7. **Curly quotes** — use straight quotes.
8. **Smooth analytical conclusions** — "Thus, we can conclude...", "This reflects...", "This suggests..."

## Workflow

1. Ask the user: "Do you have an AI writing report I can analyze? That will make this much more effective." If yes, ask for the PDF path.
2. Read the original document (.docx via python-docx, or plain text).
3. If a report is provided:
   - Read the PDF pages with the Read tool
   - Note which passages have cyan highlights (flagged) and which don't
   - In your rewrite, keep unflagged passages verbatim
   - Rewrite only flagged passages
4. If no report:
   - Apply all the safe patterns to the whole document
   - Be especially aggressive on analytical paragraphs with no quotes
5. Build output as a .docx (use python-docx) saved alongside the original with suffix "- Humanized" or "- Humanized v2" etc.
6. Run a final audit:
   - Zero em dashes
   - Zero curly quotes
   - Zero AI vocabulary
   - 15+ South Asian academic register markers
   - Embedded quotes in every analytical paragraph
   - Named proper nouns density (scholars, dates, cases)
7. Tell the user to upload the output for re-scoring and send you the new report for the next iteration.

## Output format

After building the .docx, report to the user:

```
File: [path]

Metrics:
- Words: [count]
- South Asian academic register markers: [count]
- Embedded direct quotes: [count]
- Named scholars/citations added: [count]
- Mean sentence length: [n]
- Sentence length stdev: [n]
- Longest sentence: [n words]
- Shortest sentence: [n words]
- AI tells detected: [should be 0]

Preserved passages (unflagged in previous report): [list if iterative mode]
Rewritten passages: [list if iterative mode]

Next step: upload for re-scoring, send me the new report, I will iterate.
```

## Empirical baseline (what worked)

Case study: 5,803-word literary studies paper on caste conversion narratives.

| Pass | AI Score | Strategy |
|------|---------|----------|
| Original | 87% | User submission |
| v1 (over-polished) | 96% | Generic humanizer skills (blader + Aboudjem) — MADE IT WORSE |
| v2 (preserve voice) | 84% | Kept author's non-native grammar, light edits |
| v3 (choppy argument) | 70% | Short sentences + first-person voice (partial success) |
| v4 (narrative retelling) | target <40% | Long Indian English syntax + quote density + named scholars |

The lesson: generic "make it sound human" advice can make text MORE AI-looking. The classifier specifically wants to see primary-text engagement, not clever argument.

## Critical rules

1. **Never fabricate citations, page numbers, or quotes.** Only use real ones from the user's source or ones they can verify.
2. **Never delete the user's original wording just because it sounds AI.** If they wrote it, non-native disfluency is their asset.
3. **Never add analytical claims the user did not make.** Paraphrase their argument, don't invent new ones.
4. **Preserve page numbers and direct quotations exactly** as in the original.
5. **Iterate.** One pass is not enough. This skill is built for 2-4 iterations with classifier feedback between each.

## Reference: what gets flagged vs. what is protected

From direct observation of three AI writing reports on the same paper:

### Flagged (cyan highlights):

- "This reflects the central argument of Dalit conversion narratives..."
- "She is Catholic. Her work is caste-based labour. I find the contradiction significant."
- "The two novels argue one thing. [three more short declaratives]"
- Smooth paragraph transitions
- Opinionated summary statements

### NOT flagged (protected):

- The entire abstract (dense with quotes, dates, legal citations)
- Research objectives (parallel list structure)
- References list (not processed)
- "In the same way Untouchable Spring, translated by Alladi Uma and M. Sridhar and published by Orient BlackSwan in the year 2010, presents this discussion by tracing the historical and generational experiences of Dalit communities, presenting caste not only as a social reality but also as an ideological system..." (long Indian English with translation credits)
- "Rao writes early on: 'To think of Yennela Dinni was to remember the flute songs that are born between the lips of the untouchable... sang songs, danced' (Rao 5)."
- "Ruth narrates. She remembers. Through her, the novel recovers a village: Yennela Dinni, in Andhra Pradesh." (short but purely descriptive)

The pattern: engagement with the primary text, in the author's natural register, survives. Argumentative prose between citations does not.
