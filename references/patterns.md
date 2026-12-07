# Pattern catalogue

Four tiers. Tier 0 and Tier 1 justify an edit on a single sighting. Tier 2 needs a cluster (three or more hits in a paragraph, or the same pattern across several paragraphs). Tier 3 is weak alone and only matters next to other tells.

Each entry: what it looks like, why it reads as machine-written, and the fix.

---

## Tier 0: fingerprints

These are leftovers from the chat window. One instance is enough. Fix all of them first.

**0.1 Chatbot wrapper.** "Certainly!", "Great question", "Here is a revised version", "I hope this helps", "Let me know if you'd like me to", "Feel free to", "You're absolutely right". Fix: delete the wrapper; keep the content.

**0.2 Knowledge-limit disclaimers.** "As of my last update", "While specific details are not widely documented", "based on available information". Often followed by plausible filler. Fix: state what the sources show, or cut.

**0.3 Placeholders.** "[Author Name]", "[Insert citation]", "2025-XX-XX", "Your University". Fix: fill from the author's material or flag.

**0.4 Citation markup leaks.** `turn0search0`, `citeturn0`, `:contentReference[oaicite:0]{index=0}`, `oai_citation`, `attributableIndex`, `grok-card`, `utm_source=chatgpt.com`, `utm_source=openai`, `referrer=grok.com`. Fix: remove the markup; restore a real citation or flag.

**0.5 Wrong-format markup.** Markdown `**bold**`, `## Heading` or `---` inside a .docx, LaTeX or plain email. A stray "Subject:" line on something that is not an email. Fix: convert to the target format or remove.

**0.6 Refusal and identity lines.** "As an AI language model", "I cannot browse". Fix: delete.

**0.7 Hallucinated references.** DOIs that do not resolve or resolve to a different paper, books with no page numbers supporting a specific claim, authors who do not exist. Fix: never "repair" by guessing. Flag for the author.

---

## Tier 1: strong

**1.1 Not X but Y (epanorthosis).** Asserting by first denying something nobody claimed. Forms: "not X, but Y"; "not just X, but also Y"; "It's not X. It's Y."; "X isn't the problem. Y is."; "The question isn't X. It's Y."; "less about X and more about Y"; "X, or rather Y"; "stops being X and starts being Y"; "It feels like X. It's actually Y." Research on this figure finds three or more in a short passage is a strong sign of generated text. Fix: state Y. Keep a contrast only if someone actually holds X, and then name them.

**1.2 Negative listing.** "Not a tool. Not a framework. A philosophy." "No more manual tuning, no more brittle pipelines." Fix: state the positive claim once.

**1.3 Punchy closers and dramatic fragments.** Paragraphs ending on a one-line verdict ("That's the real win.", "And that changes everything.", "The result? Faster training."). Staccato rows: "Fast. Simple. Effective." Fix: cut the closer if it repeats the paragraph; merge fragments into a sentence that makes a claim.

**1.4 Sayings that sound deep.** "At its core", "The real question is", "X is a feature, not a bug", "Data is the new oil", "the language of", "in a world where". Fix: replace with the concrete claim or cut.

**1.5 Run-ups and throat-clearing.** "Here's the thing:", "Let's dive in", "Let's break this down", "Here's what you need to know", "It turns out", "The truth is", "Honestly?", "Make no mistake", "Let that sink in", "This is where it gets interesting". Fix: delete and name the thing.

**1.6 Arguing with no one.** Raising an objection or alternative nobody made, in order to knock it down. "A tempting approach would be...", "Some might argue...", "You might think...". Fix: delete. Keep real objections, attributed to whoever made them.

**1.7 Question answered at once.** "So what does this mean? It means..." "Why does this matter? Because..." Fix: make the statement.

**1.8 Inflated significance.** "stands as a testament to", "marks a pivotal moment", "plays a vital/crucial/significant role", "leaves an indelible mark", "underscores the importance of", "a key turning point", "reflects broader trends", "setting the stage for". Fix: keep the fact, drop the significance claim, end on a fact.

**1.9 Promotional language.** "nestled", "boasts", "vibrant", "rich heritage", "breathtaking", "renowned", "state-of-the-art" (as praise), "groundbreaking", "game-changing", "seamless". Fix: say what the thing is and what it does.

**1.10 Challenges-and-outlook ending.** "Despite these challenges, X continues to thrive", "Future research holds great promise", "remains an exciting avenue", a closing section called "Challenges and Future Outlook" that says nothing specific. Fix: name the specific limitation and the specific next step, or end on the last result.

**1.11 Writing about the document.** "In this section, we will explore", "As discussed above", "The following table compares", "Let me walk you through", "This essay argues that... The rest of this essay explains". Fix: cut the narration. Keep a roadmap only where the venue expects one (the last paragraph of a paper's introduction), and make it specific.

**1.12 Heading echo.** First sentence repeats the heading: "Data Collection. Data collection is a crucial step in..." Fix: start with content.

---

## Tier 2: medium (act on clusters)

**2.1 AI vocabulary.** See `vocabulary.md`. Words that rose sharply after ChatGPT and keep co-occurring. One "crucial" is fine; "crucial", "pivotal" and "underscore" in one paragraph is not.

**2.2 Copula avoidance.** "serves as", "stands as", "functions as", "boasts", "features", "offers", "represents" used instead of is, are, has. Fix: plain verb.

**2.3 Shallow -ing tails.** A participle phrase tacked onto a fact to claim meaning: ", highlighting the need for...", ", underscoring...", ", reflecting...", ", ensuring...", ", fostering...", ", contributing to...", ", paving the way for...". Fix: if the source supports the claim, make it its own sentence with a subject; otherwise cut.

**2.4 Borrowed authority.** "Experts agree", "Studies show", "Researchers have noted", "A growing body of literature suggests" with no citation, or with more sources claimed than cited. Fix: cite the real source or remove the attribution. Lack of a citation alone is not a tell.

**2.5 Vague association.** "is linked to", "is associated with", "plays a role in", "is closely tied to", "has implications for". Fix: name the actual relation (causes, predicts, is part of, was measured by) if known; if it really is unknown, the vague wording is honest and stays.

**2.6 Forced triads.** Three adjectives or three clauses where the content has two or four. "efficient, scalable, and robust". Three triads in a page is a pattern. Fix: keep the items that are true and specific.

**2.7 Repeated openings and mirrored paragraphs.** Several sentences starting the same way; every paragraph built as claim, elaboration, verdict; paragraphs of near-equal length. Fix: merge, reorder, vary by content.

**2.8 Metronome rhythm.** Sentence lengths clustered around 18 to 25 words, or alternating long-short on schedule. `scan.py` reports the coefficient of variation. Fix: let content set length.

**2.9 Stock transitions in density.** "Moreover", "Furthermore", "Additionally", "Notably", "Importantly", "Consequently" opening sentence after sentence. Weak alone. Fix: drop most of them; the order of sentences already carries the logic.

**2.10 Hedge stacks.** "may potentially", "could possibly suggest", "it is important to note that", "it is worth noting", "it should be noted". Fix: one hedge, where the evidence calls for it.

**2.11 False agency.** Inanimate subjects doing human things: "the landscape is shifting", "the data tells a story", "the culture rewards". Fix: name who acts. Scientific "the results suggest" is a field convention and stays.

**2.12 Compressed abstraction.** Explicit causal chains replaced by summary nouns: "This reflects the complex interplay of social and economic factors." Fix: write the causal chain the author actually has. If there is none, the sentence was filler.

**2.13 Lexical over-diversity.** Rare, Latinate, long words where common short ones do; synonym cycling ("the model... the architecture... the framework... the system" for one thing). Fix: common words, repeated key terms.

**2.14 Newer-model jargon.** Vocabulary that spread with 2025-26 models, especially coding agents: "load-bearing", "gated on", "footgun", "surface" as a verb, "quietly", "genuinely", "the real X", "worth flagging", "does the heavy lifting", "first-class". See `vocabulary.md`. Fix: plain wording.

**2.15 Sycophancy and validation.** In replies and reviews: "Great point", "You've identified something important", "This is a really thoughtful approach". Fix: delete; answer.

**2.16 Re-explaining what the reader knows.** A reply that rebuilds background before reaching the point. Act only when it is clearly a reply. Fix: lead with the answer.

**2.17 Summary closers.** "In summary", "Overall", "Ultimately", "In conclusion" closing a short piece or every section. Fix: cut; a paper's Conclusion section is the exception.

---

## Tier 3: weak alone

**3.1 Dashes.** Em dashes, en dashes, spaced hyphens used as all-purpose connectors. Model rewrites raise dash frequency several-fold. Fix: match the author's dash rate; with no sample, use commas, colons, parentheses or full stops. Skip code, ranges (pp. 12-18), and compounds.

**3.2 Bold as decoration.** Bold scattered through prose; bulleted lists where every item starts with a bold label and a colon. Fix: remove; turn labelled lists into prose where the content is an argument.

**3.3 Heading style.** Title Case headings where the venue uses sentence case, emoji in headings, horizontal rules between every section, small tables that would read better as a sentence.

**3.4 Curly quotes.** Fix to the target format's convention. Word processors produce them too, so never evidence alone.

**3.5 Passive with the actor removed** outside methods sections. Fix: restore the actor when it matters who did it.

**3.6 Lazy extremes.** every, always, never, everyone, nobody, all. Fix: the real scope.

**3.7 Empty adverbs.** really, truly, deeply, fundamentally, inherently, incredibly, crucially, simply, actually, literally. Fix: cut.

**3.8 Uniform lists.** Every list has three or five items; every item the same length.

---

## Academic patterns

These show up specifically in papers, theses and reviews.

**Papers (CS, science, engineering)**
- Opening template: "In recent years, X has attracted increasing attention due to its wide range of applications in..." Start with the problem instead.
- "has garnered significant attention", "has emerged as a promising", "a pivotal role in", "remains underexplored", "remains an open challenge", "bridges the gap", "paves the way", "sheds light on", "a comprehensive/holistic framework", "a novel X" stacked on every noun.
- "Our contributions are threefold" followed by three bullets that each start with "We propose/introduce/demonstrate". Keep the list if the venue expects it; cut the inflation inside it.
- "Extensive experiments demonstrate the effectiveness and superiority of our approach." Replace with the actual result and dataset.
- "Notably," before a number. Just give the number.
- Results prose that restates the table. Say what the table does not.
- Related work where every paragraph ends with "However, these methods fail to..." in the same words.
- Limitations section with generic statements ("may not generalise to all settings"). Name the setting.

**Humanities and social science**
- "This highlights the complex interplay between", "serves as a powerful critique of", "challenges dominant narratives", "invites the reader to", "a poignant reminder", "navigates the tension between", "through the lens of", "speaks to", "resonates with", "a nuanced portrayal".
- Every paragraph closing with an interpretive verdict ("Thus, the novel exposes...").
- Analysis that floats above the text. Fix: retell what happens in the text and quote it, with page numbers the author supplied.
- Note: the older turnitout advice to add register filler ("it is pertinent to mention", "needless to say") is dropped. Those phrases are filler in any register. Keep them only where they are the author's own habit, at the author's rate.

**Reviews and reports**
- Strengths and weaknesses each in exactly three bullets with bold labels.
- "The paper is well-written and easy to follow" plus generic requests ("more experiments would strengthen the paper"). Name the experiment.
