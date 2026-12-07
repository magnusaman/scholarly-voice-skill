# scholarly-voice

A Claude skill that takes the machine sound out of a draft and puts the author's voice back in, without changing what the draft says.

It combines the pattern work from Wikipedia's "Signs of AI writing", blader/humanizer and stop-slop with 2025-26 research on how newer models (GPT-5.x, Claude 4.x, Gemini 3.x) change style when they write or rewrite. It is tuned for papers, theses and academic email, and works on anything else too.

## What it does

- Finds tells in four tiers, from chat leftovers ("I hope this helps", `oaicite` markup) to weak signals like dashes and curly quotes, and fixes them in proportion: fingerprints always, strong patterns on sight, weak ones only in clusters.
- Rewrites whole paragraphs instead of swapping words, because the sentence skeleton (not X but Y, triads, punchy closers, -ing tails) gives text away more than vocabulary does.
- Matches a writing sample. Model rewrites cut contractions and first person, raise dashes and commas, and inflate vocabulary; the skill measures your sample and steers back to it.
- Checks facts after every rewrite: numbers, citation markers, quotations and names must survive.
- Never invents a citation. Gaps get a visible `[citation needed]`.

## Install

```bash
git clone https://github.com/magnusaman/scholarly-voice-skill ~/.claude/skills/scholarly-voice
```

For Claude.ai, zip the folder and upload it as a skill.

## Use

```
Use scholarly-voice on chapter3.docx. Here is a sample of my writing: sample.docx
Use scholarly-voice in detect mode on this abstract: ...
Use scholarly-voice in light mode on my draft (I wrote it, just remove the obvious tells).
```

The scanner also works on its own:

```bash
python scripts/scan.py scan draft.docx          # tells by tier + voice metrics
python scripts/scan.py profile my-sample.docx   # your baseline
python scripts/scan.py compare draft.docx "draft - Edited.docx"   # did any fact change?
```

## Layout

```
SKILL.md                         workflow and rules
references/patterns.md           pattern catalogue, four tiers + academic patterns
references/vocabulary.md         word lists by tier and model era, with plain replacements
references/voice-calibration.md  research on style shifts, sample matching, honest limits
references/examples.md           before/after passages
scripts/scan.py                  scanner, voice profile, fact check
```

## What it will not do

It does not promise to beat AI detectors, and it does not use tricks aimed at them (invisible characters, homoglyphs, planted typos). Current detectors are trained on humanizer output, and no rewrite can guarantee a result. What it does is make the writing specific, plain and yours. If your university or venue asks you to disclose AI assistance, that still applies.

## Credits

- Wikipedia: Signs of AI writing, WikiProject AI Cleanup (CC BY-SA 4.0)
- [blader/humanizer](https://github.com/blader/humanizer) (MIT)
- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) (MIT)
- Ideas from [Aparnabuilds/humanizer](https://github.com/Aparnabuilds/humanizer) (tiered vocabulary, claims honesty), [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) (scoring, fact check), [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) (scientific writing) and [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing) (multi-pass editing)
- Research papers are listed in `references/voice-calibration.md`

Pattern descriptions are rewritten in this repo's own words.

## License

MIT
