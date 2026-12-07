# Voice calibration

Pattern removal fixes what a reader notices. Calibration fixes what a reader feels: text that has no tells but still sounds like nobody in particular. This file covers what the research says model rewriting does to style, and how to steer back to the author.

## What model rewriting does to a human draft

van Nuenen (arXiv 2604.22142, 2026) gave 300 personal narratives to GPT-5.4, Claude Sonnet 4.6 and Gemini 3.1 Pro with an "improve this" prompt and measured 13 style markers. All three models moved every marker the same way:

| Marker | Average change |
|---|---|
| Contractions | down about 31% |
| First-person pronouns | down about 9% |
| Function-word share | down about 8% |
| Share of text from the 50 most frequent words | down about 12% |
| Lexical diversity (MTLD) | up about 53% |
| Comma frequency | up about 67% |
| Dash frequency | up about 326% |
| Mean word length | up about 9% |
| Mean sentence length | up about 7% |
| Emotion words | up about 14% |

Narration also shifted from inside the experience to a distance, and from explicit causal reasoning ("because I...") to compressed abstraction. A voice-preserving prompt cut the overall effect by about a third, but lexical diversity still rose and the causal shift was the hardest to stop.

So the direction to correct in is clear:
- keep contractions and first person at the author's rate;
- keep small, common words; do not "upgrade" vocabulary;
- bring dashes and commas back down;
- keep word and sentence length where the author had them;
- keep emotion at the author's level, not higher;
- keep causes explicit.

## Generating vs editing

A 2026 stylometry study (arXiv 2608.27855; 45,000 documents, 8 models, 5 domains) found that text a model generates carries a stable trace, mainly higher entropy and much higher lexical diversity than human text. Text a model only edits carries a much weaker and different trace (mostly fewer content words) and stays close to its human source.

Practical consequence: the most human result comes from an author's draft edited lightly. When the input is model-generated, the rewrite has to do real work on vocabulary and structure, not just swap words.

## What detectors can and cannot do (for honest expectations)

- Commercial detectors now train on humanizer output. Pangram reports above 90% accuracy on every major humanizer it tested (August 2025), and a University of Chicago study (Jabarian and Imas, 2025) found it was the only one of four commercial detectors whose results held up against humanizers.
- Epoch AI (2026): plainly prompted model text was missed less than 1% of the time; text written to imitate an author from five samples was missed about 13% of the time, and scientific imitations about 26%. Even the best case is a coin flip that lands the wrong way often.
- Detectors also err the other way. Liang et al. (Patterns, 2023) found common detectors flagged more than half of non-native English essays as AI-written. Plain, careful prose by a non-native writer can be flagged.

Conclusion: this skill makes writing better and less generic. It cannot promise any classifier result, and it should never be described as doing so.

## Using an author sample

Run `scan.py profile` on the sample and on the draft. Bring the draft towards the sample on:

- sentence length mean and spread (coefficient of variation);
- dashes, commas and semicolons per 100 words;
- contractions per 100 words;
- first-person pronouns per 100 words;
- function-word share;
- lexical diversity (MATTR);
- paragraph length.

Also read the sample for habits the script cannot count: favourite connectors, how they open paragraphs, whether they hedge, how they cite, regional spelling, constructions from their first language. Keep these, including the "imperfect" ones, as long as they are grammatical in the author's variety of English.

## Defaults when there is no sample

Rough starting points, not rules.

| Register | Sentence length | Dashes per 100 words | Contractions | First person |
|---|---|---|---|---|
| Journal or conference paper | mean 18-24, wide spread | near 0 | none | "we" where the field uses it |
| Thesis chapter (humanities) | mean 20-30, wide spread | near 0 | none | sparing "I" if the field allows |
| Email or message | mean 10-16 | near 0 | yes | yes |
| Blog or essay | mean 12-20, very wide spread | low | yes | yes |

## Sources

- van Nuenen, "Voice Under Revision" (arXiv 2604.22142, 2026)
- "AI Writers Have a Consistent Stylometric Footprint, but AI Editors Do Not" (arXiv 2608.27855, 2026)
- Rallapalli et al., "Interpretable Stylistic Variation in Human and LLM Writing" (EMNLP Findings 2026)
- "Artificial Epanorthosis" (arXiv 2607.21498, 2026)
- Kousha and Thelwall, LLM terms in academic papers (arXiv 2509.09596; Scientometrics 2026)
- "Large Language Models Have Not Yet Transformed Science" (arXiv 2611.22975)
- Kobak et al., excess vocabulary in PubMed abstracts (arXiv 2406.07016)
- Juzek and Ward, lexical overuse and human feedback (COLING 2025; arXiv 2508.01930)
- Masrour, Emi and Spero, DAMAGE (GenAIDetect 2025); Pangram humanizer benchmark (2025)
- Jabarian and Imas, BFI Working Paper 2025-116
- Epoch AI, detector false negatives (2026)
- Liang et al., GPT detectors are biased against non-native English writers (Patterns, 2023)
- Wikipedia: Signs of AI writing (WikiProject AI Cleanup)
