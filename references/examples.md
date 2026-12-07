# Examples

All passages are invented for illustration. Citations in them are placeholders, not real sources.

## 1. Paper abstract (computer vision)

**Before**

> In recent years, scene text spotting has garnered significant attention due to its wide range of applications. However, low-resource scripts remain largely underexplored, posing unique challenges for existing methods. In this paper, we propose a novel and robust framework that seamlessly integrates visual and linguistic cues, enabling accurate recognition across diverse scripts. Extensive experiments on three benchmarks demonstrate the effectiveness and superiority of our approach, underscoring its potential to pave the way for more inclusive OCR systems.

Tells: opening template, "garnered significant attention", "underexplored", "posing unique challenges", "novel and robust", "seamlessly", -ing tail ("enabling"), "Extensive experiments demonstrate the effectiveness and superiority", "underscoring", "pave the way". Nothing in it is specific.

**After**

> Scene text spotters trained on Latin and Chinese data fail on most Indian scripts, where conjunct characters and the headline stroke break the assumptions behind character-level decoders. We add a script-aware language prior to a standard spotting pipeline and train it with 40k synthetic images per script. On three benchmarks covering six scripts, it improves end-to-end F-score by 4.1 to 9.8 points over the strongest baseline, with the largest gains on Bengali and Odia.

Every number in the "after" must come from the author. If the author has not given them, the rewrite keeps the claim at the level the author supports and flags the gap: "improves end-to-end F-score over the baseline [author: add figures]".

## 2. Humanities thesis paragraph

**Before**

> Tagore's vision of education serves as a powerful critique of colonial pedagogy. Through the lens of Santiniketan, he challenges dominant narratives of discipline and rote learning, highlighting the intricate interplay between freedom, nature, and imagination. It is not merely a school; it is a philosophy of childhood. Ultimately, Tagore's work stands as a testament to the enduring power of creative education.

Tells: "serves as", "powerful critique", "through the lens of", "challenges dominant narratives", -ing tail, "intricate interplay", triad, not-X-but-Y, "Ultimately", "stands as a testament", "enduring power". The paragraph has no text, no quote, no page.

**After**

> In "The Parrot's Training" Tagore tells of a king's bird that is educated by being stuffed with pages of books until it dies, and the courtiers report that its education is complete (p. [author's edition]). The story is aimed at the colonial school, where learning meant recitation and the child was judged by what could be pushed into him. Santiniketan was built the other way round: classes under trees, no fixed walls, and a timetable that left room for music and walking. Tagore's complaint against the colonial classroom was that it separated the child from nature and from his own curiosity, and the school was his attempt to keep both.

Retells and quotes the text instead of floating above it. The page number is left for the author because the edition is theirs.

## 3. Results paragraph

**Before**

> Notably, our method achieves state-of-the-art performance across all metrics. This highlights the importance of incorporating temporal context. Furthermore, the ablation study reveals that each component plays a crucial role, demonstrating the effectiveness of our design choices.

**After**

> Our method has the best score on all four metrics in Table 2. Most of the gain comes from temporal context: removing it costs 6.2 points of mAP, while removing the auxiliary loss costs 0.8 (Table 4).

The ablation sentence now says which component matters and by how much, which the original hid behind "each component plays a crucial role".

## 4. Email to a supervisor

**Before**

> Dear Professor,
>
> I hope this email finds you well. I wanted to reach out regarding the revised manuscript. I've carefully addressed all of the reviewers' comments, ensuring that each concern has been thoroughly resolved. Additionally, I've enhanced the related work section to provide a more comprehensive overview of the landscape. Please let me know if you have any feedback — I'm happy to make further changes!
>
> Best regards

**After**

> Dear Professor Rao,
>
> The revised manuscript is attached. I've answered all 14 reviewer comments; the response letter lists each one with the change and its line number. The biggest change is in related work, where I added the two video text spotting papers Reviewer 2 asked about.
>
> Could you look at the response to comment 9 in particular? I disagreed with the reviewer there and want to check the tone.
>
> Thanks,
> Neha

The greeting and sign-off stay; they are normal in email. The rewrite replaces "carefully", "thoroughly", "enhanced", "comprehensive overview of the landscape" with what was done, and turns the generic offer into a specific question.

## 5. Light mode on a human draft

**Before** (the author's own draft, one tell)

> We tried three augmentation strategies. The first one, random perspective warp, helped a lot on curved text — it basically fixed the failures on the CTW subset. The other two didn't do much.

**After**

> We tried three augmentation strategies. The first one, random perspective warp, helped a lot on curved text and fixed most of the failures on the CTW subset. The other two didn't do much.

Only the dash and "basically" changed. The contractions, "helped a lot" and "didn't do much" are the author's voice and stay.
