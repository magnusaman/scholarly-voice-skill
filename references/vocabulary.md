# Vocabulary

Words are the weakest evidence on their own and the easiest thing to fix, which is why models now avoid the famous ones and drift to new ones. Treat this list as a prompt to look at the sentence, not as a ban. Watched words inside quotations, titles, proper names and technical terms stay.

## How the lists were built

- Wikipedia's "Signs of AI writing" groups words by era. GPT-4 (2023 to mid-2024): delve, tapestry, testament, and the broadest list. GPT-4o (mid-2024 to mid-2025): align with, highlighting, crucial, pivotal, underscore. GPT-5 era (mid-2025 on): emphasizing, enhance, highlighting, showcasing, and wording about notability and coverage.
- Kousha and Thelwall (2025-26), 2.4M PubMed Central full texts: delve, underscore and intricate grew most from 2022 to 2024; papers using "underscore" six or more times grew by over 10,000%; papers using one of these words became much more likely to use the others.
- "Large Language Models Have Not Yet Transformed Science" (arXiv 2611.22975), 2.5M full texts: surge words underscore, emphasize, establish, exhibit, emerge, confirm, rigor, underexplore, complicate, elevate; rise-and-drop words delve, realm, endeavor, signify, intricate; declining words good, show, happen, bigger, kind. The declining words are a hint: plain words are what people used before.
- Juzek and Ward (COLING 2025; 2025 follow-up): overuse is linked to learning from human feedback, where raters preferred texts with these words.
- 2026 community analyses of coding-agent output ("Claudish", the "load-bearing" PR study): a compressed technical register built from engineering jargon.

## Tier A: replace on sight

| Word | Usually means |
|---|---|
| delve (into) | look at, study, examine |
| tapestry, mosaic, symphony | mix, range, or name the parts |
| testament (to) | shows, is evidence of |
| intricate, intricacies | complex, details |
| meticulous(ly) | careful(ly), or cut |
| realm | field, area |
| multifaceted | has several parts (name them) |
| underscore(s) | shows, or cut |
| showcase | show |
| pivotal | important, central, or cut |
| vibrant | lively, active, or cut |
| nestled | is in, lies in |
| embark (on) | start |
| beacon, cornerstone, linchpin | name what it does |
| bustling | busy |
| plethora, myriad | many |
| unwavering, indelible, enduring | lasting, or cut |
| garner(ed) | got, received |
| commendable, noteworthy | good, or cut |
| paramount | most important |
| seamless(ly) | without extra steps, or cut |
| groundbreaking, cutting-edge, game-changer, revolutionize | new, or the specific improvement |
| harness, leverage (non-financial) | use |
| unlock, unleash, empower | allow, let, enable |
| elevate | raise, improve |
| foster | build, encourage |
| navigate (non-literal) | deal with, handle |
| landscape (non-literal) | field, situation |
| journey (non-literal) | process, path |
| interplay | interaction |
| endeavor | effort, attempt |
| bolster, spearhead | support, lead |
| ever-evolving, fast-paced, in today's world | cut |

## Tier B: flag in clusters

crucial, vital, essential, key (adjective), robust (non-statistical), comprehensive, notable, notably, significant and significantly (non-statistical), enhance, emphasize, highlight, ensure, align with, resonate, profound, rich, diverse array, dynamic, innovative, novel (repeated), streamline, insights, valuable, invaluable, facilitate, utilize, establish, exhibit, emerge, rigor, underexplored, complicate, holistic, nuanced, framework (non-technical), additionally, moreover, furthermore.

Three or more Tier B words in a paragraph: rewrite the paragraph. One: leave it.

## Tier C: newer-model register (2025-26)

Observed in model output and widely remarked on, mostly in technical and agentic writing. Fine in their literal technical senses.

load-bearing (assumption, test, paragraph), gated on, footgun, surface (verb: "surface the issue"), quietly ("quietly breaks"), genuinely, honestly, the real X ("the real problem"), worth flagging, worth noting, does the heavy lifting, doing a lot of work, first-class, sharp edges, the shape of (the problem), sits at the intersection of, in practice, concretely, net effect, the interesting part, lands ("that lands").

## Phrases

Opening: In recent years; In today's; In the ever-evolving; When it comes to; It is worth noting that; It is important to note that; Here's the thing; Let's dive in.

Middle: plays a crucial role in; a wide range of; a deeper understanding of; sheds light on; paves the way for; bridges the gap; in the realm of; at its core; in terms of; the fact that; serves as a; stands as a.

Closing: In conclusion (outside a Conclusion section); Overall; Ultimately; holds great promise; remains to be seen; continues to evolve; opens new avenues; a step towards.

## Plain-word bias

When in doubt, choose the word a tired expert would say out loud: use, show, find, get, make, need, help, start, part, big, good, because, so, but. Models under-use these, and research on model rewrites finds they push vocabulary towards rarer, longer words.
