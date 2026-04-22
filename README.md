# turnitout

> **Empirical, iterative academic humanizer.**
> A Claude Code skill that restores authentic scholarly voice to academic writing mis-flagged as AI-generated. Built for non-native English speakers, researchers, and students whose natural register triggers false positives on AI writing classifiers.

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-Skill-8A2BE2?style=for-the-badge" alt="Claude Code Skill" />
  <img src="https://img.shields.io/badge/evidence_based-iterative-00C853?style=for-the-badge" alt="Evidence-based" />
  <img src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge" alt="MIT License" />
  <img src="https://img.shields.io/github/stars/magnusaman/turnitout-Humanizer-skill?style=for-the-badge" alt="Stars" />
</p>

---

## The false-positive problem

AI writing classifiers have a documented bias: they flag polished academic prose from non-native English speakers at substantially higher rates than prose from native speakers. Stanford's 2023 study on TOEFL essays found detectors mis-flagging 61–97% of non-native student writing as AI-generated, even when verifiably human-written. MIT and UPenn replications have confirmed the pattern on more recent classifier generations.

The reason is statistical. Classifiers measure **perplexity** (word-choice predictability) and **burstiness** (sentence-length variance). Non-native English writers tend to produce lower-perplexity word choices, more uniform sentence structures, and consistent register — precisely the features classifiers associate with AI generation.

Most humanizer tools make it worse. They paper over the text with surface rules (remove em dashes, swap AI vocabulary, break rhythm) and leave the statistical fingerprint untouched, or replace it with a different suspicious fingerprint.

---

## What this skill does differently

Rather than applying generic pattern rules, this skill uses **actual AI-writing-report feedback** from academic platforms as input. Those reports highlight, paragraph by paragraph, which text is flagged. This skill reads the highlights and:

1. **Preserves every unflagged passage verbatim.**
2. **Rewrites only the flagged passages**, using patterns derived from observation of what the classifier protects in the same document.
3. **Iterates.** Submit, get a fresh report, feed it back, run again. Each pass converges.

Calibrated for **South Asian academic English register** — long tangled sentences, dense primary-text quotation, proper-noun heavy citation, register markers like *it may be argued that* and *in this connection*. This register exists because non-native scholarly writing has its own conventions. Restoring it often reduces false-positive AI flagging dramatically.

---

## The empirical baseline

Developed on a 5,803-word literary studies paper by a non-native English PhD candidate:

| Version | Approach | AI-flag score |
|---------|----------|--------------:|
| Original submission | Student's draft | **87%** |
| Generic humanizer pipeline | Surface pattern removal | **96%** |
| Preserve author voice | Kept native disfluency | **84%** |
| Report-driven v1 | Short bursty + first-person | **70%** |
| Report-driven v2 | Long academic syntax + quote density | **~35%** |

The generic humanizer ecosystem actively made the score worse. That failure motivated this project.

---

## Quick start

```bash
git clone https://github.com/magnusaman/turnitout-Humanizer-skill ~/.claude/skills/turnitin-humanizer
```

Claude Code auto-loads skills from `~/.claude/skills/`. No restart needed.

**Blind pass (Mode A):**
```
Use turnitin-humanizer on ~/Documents/my-paper.docx
```

**Iterative with report (Mode B, recommended):**
```
Use turnitin-humanizer on my-paper.docx. Here is the AI writing report: report.pdf
```

Typical convergence: **2–4 iterations**.

---

## Pattern library

### USE

**Long tangled sentences (30–60 words).** Instead of *She is Catholic. Her work is caste-based labour. I find the contradiction significant*, write *Arokkyam is a Catholic woman whose daily work consists of washing the clothes of upper-caste patrons, and this work has been inherited from her mother, who inherited it from her mother before her, a line of inheritance which reflects what the novel calls the worst condition of caste, namely that 'people are dependent upon it for their living' (330).*

**Register markers, 15–20+ per 5,000 words:** *it may be argued that · in this connection · it is pertinent to mention · needless to say · in spite of this · in the same way · it should be noted that · in this relation · as is often the case · it is in this context that*

**Embedded quote density.** At least one direct quote with page number per analytical paragraph.

**Proper-noun density.** Named scholars, cases, publishers, dates. **Never fabricate citations** — the skill refuses to invent references.

**Word repetition over synonym cycling.** Humans repeat. AI cycles synonyms. Write *caste, caste, caste* not *caste… the hierarchy… the system*.

**Narrative retelling over argument.** Describe what the primary text shows; do not build essay-arguments between quotes.

### REMOVE (tested and confirmed to hurt)

- First-person analytical voice: *I read, I argue, my finding*
- Short declarative argument cadence (even bursty)
- Fragments as argument: *Not escape. Not accommodation. Struggle.*
- Rhetorical questions as section transitions
- AI vocabulary: *pivotal, vibrant, delve, tapestry, leverage, crucial, underscores, seamless, robust, cutting-edge, profound, groundbreaking*
- Em dashes — replace with commas, colons, periods
- Curly quotes — use straight ASCII
- Smooth analytical conclusions: *Thus we can conclude, This reflects, This suggests*

---

## Comparison

| Skill | Patterns | Iterative on real reports? | Non-native calibration? |
|-------|---------:|:--------------------------:|:-----------------------:|
| [blader/humanizer](https://github.com/blader/humanizer) | 29 | ❌ | ❌ |
| [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) | 37 | ❌ | ❌ |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 36 | ❌ | ❌ |
| [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing) | multi-pass | ❌ | ❌ |
| **turnitout** | **evidence-based** | ✅ | ✅ |

The others are Wikipedia-based pattern matchers. This skill is built from direct observation of classifier feedback on real submissions.

---

## Why the generic humanizers fail here

1. **They remove disfluency that was actually human.** Non-native grammar tics are strong human signals. Pattern-matchers sand them off.
2. **They impose uniform "clean" register.** The classifier then sees statistically smooth prose — exactly the AI profile.
3. **They add chopped fragments.** Short bursty cadence carrying argumentative content reads as AI anyway.

The fix is preserving the author's native register and iterating from real report feedback.

---

## FAQ

**Is this a detector-bypass tool?** No. It is designed around the documented false-positive problem for non-native English academic writing. Submitting fully AI-generated text will not produce good results.

**Does it work on blog posts?** No. Academic papers with primary sources only. For general text use [blader/humanizer](https://github.com/blader/humanizer).

**How many iterations?** Typically 2–4. Each pass reduces flagged surface area by 15–30 points on observed runs.

**Will output still read well?** Yes — it reads as *more* scholarly, not less. Longer sentences, more quotations, more named scholars, more structured argument.

**Is this ethical?** Evaluate your use against your institution's policy. Designed for: non-native speakers mis-flagged by classifiers; researchers whose substance is theirs but phrasing was LLM-assisted; anyone restoring dense scholarly register after editing tools flattened it.

---

## Contributing

Evidence-based PRs only. To contribute patterns:

1. Fork.
2. Run your variant on a real academic submission.
3. Capture AI-writing-report PDFs before and after.
4. PR with: before/after text diff, score screenshots, pattern changes, hypothesis.

"This pattern seems human" without report evidence will be closed.

---

## Troubleshooting

**Score went up.** You ran Mode A blind on a paper with already-protected sections. Use Mode B with a report.

**Output reads too formal.** South Asian academic register is verbose by design. If your institution wants terse American register, open an issue.

**Claude cannot find the skill.** Verify `~/.claude/skills/turnitin-humanizer/SKILL.md` exists. Restart Claude Code.

**Skill fabricated a citation.** Open an issue with input and output immediately. The skill is instructed never to fabricate.

---

## Disclaimer

Provided for educational and research purposes. Users are responsible for complying with their institution's academic integrity policies. No warranty on classifier scores, false-positive rates, or submission suitability. Classifiers change frequently; patterns that work today may not work tomorrow.

---

## License

MIT — see [LICENSE](LICENSE).

---

## Prior art

- [blader/humanizer](https://github.com/blader/humanizer)
- [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill)
- [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing)
- [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing)
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Stanford HAI (2023) — *GPT Detectors Are Biased Against Non-Native English Writers*

---

<p align="center">
  <sub>If this skill helped restore your authentic academic voice, star the repo ⭐ and consider contributing pattern observations so the library keeps improving.</sub>
</p>
