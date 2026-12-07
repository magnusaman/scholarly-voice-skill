#!/usr/bin/env python3
"""scholarly-voice scanner.

  scan.py scan FILE      list pattern hits by tier, plus voice metrics
  scan.py profile FILE   voice metrics only (use on an author sample)
  scan.py compare A B    check that numbers, citations, quotes and names in A survive in B

FILE can be .txt, .md, .tex or .docx (needs python-docx). Use - for stdin.
Add --json for machine-readable output.
"""
import json
import re
import statistics
import sys
from collections import Counter

# ---------------------------------------------------------------- reading

def read_text(path):
    if path == "-":
        return sys.stdin.read()
    if path.lower().endswith(".docx"):
        try:
            import docx
        except ImportError:
            sys.exit("python-docx is needed for .docx files: pip install python-docx")
        d = docx.Document(path)
        paras = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                for cell in row.cells:
                    paras.append(cell.text)
        return "\n\n".join(paras)
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def strip_code(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"\$\$.*?\$\$|\$[^$\n]*\$", " ", text, flags=re.S)
    text = re.sub(r"https?://\S+", " ", text)
    return text


def strip_quotes(text):
    """Remove quoted material so watched words inside quotations are not counted."""
    return re.sub(r'"[^"\n]{0,600}"|“[^”\n]{0,600}”', " ", text)


def sentences(text):
    text = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[\"'“(\[]?[A-Z0-9])", text)
    return [p.strip() for p in parts if len(p.split()) >= 2]


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n|\n", text) if len(p.split()) >= 8]


WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")

FUNCTION_WORDS = set("""a an the and or but if so because as of in on at to for from by with about into over
under after before between through during without within than then that this these those it its they them their
he him his she her we us our i me my you your is are was were be been being have has had do does did not no
can could will would shall should may might must which who whom whose what when where why how there here
all any some each such more most other only very also just too up out off again further once""".split())

# ---------------------------------------------------------------- patterns

def wl(words):
    return r"\b(?:" + "|".join(words) + r")\b"

TIER0 = {
    "chatbot wrapper": r"\b(?:certainly!|of course!|great question|i hope this helps|let me know if|feel free to|you'?re absolutely right|here is (?:a|the) (?:revised|rewritten|updated) version|happy to help|would you like me to)",
    "knowledge-limit disclaimer": r"\b(?:as of my (?:last|latest) (?:update|knowledge)|my knowledge cutoff|not widely documented|based on (?:the )?available information)",
    "placeholder": r"\[(?:insert|your|author|name|citation(?! needed)|date|company)[^\]]*\]|\b20\d\d-XX-XX\b",
    "citation markup leak": r"turn\d+search\d+|cite\s*turn|contentReference\[|oaicite|oai_citation|attributableIndex|grok-card|utm_source=(?:chatgpt|openai|perplexity|copilot)|referrer=grok",
    "markdown in prose": r"\*\*[^*\n]+\*\*|^#{1,6}\s|^-{3,}\s*$",
    "AI identity line": r"\bas an ai(?: language model)?\b|\bi (?:cannot|can't) browse\b",
}

TIER1 = {
    "not X but Y": r"\bnot (?:just|only|merely|simply)\b[^.;:!?]{1,80}\bbut\b|\bit'?s not\b[^.!?]{1,60}[.;,]\s*it'?s\b|\b(?:isn'?t|is not|wasn'?t|was not) the (?:problem|point|question|issue|goal)\b|\bless about\b[^.!?]{1,60}\bmore about\b|\bor rather\b|\b(?:is|was|are|were)(?:n'?t| not) (?:just |only |merely |simply )?[^.;!?]{1,60}[;,.]\s*(?:it|they|this|that)(?:'s| is| was| are| were)\b|\bstops? being\b[^.!?]{1,40}\bstarts? being\b",
    "negative listing": r"(?:^|[.!?]\s+)(?:Not|No) (?:a |an |more )?[^.!?]{1,40}\.\s+(?:Not|No) (?:a |an |more )?[^.!?]{1,40}\.",
    "staged run-up": wl([r"here'?s the thing", r"let'?s dive in", r"let'?s break (?:this|it) down", r"here'?s what you need to know", r"it turns out", r"the truth is", r"make no mistake", r"let that sink in", r"this is where it gets interesting", r"here'?s why", r"the uncomfortable truth", r"let me be clear"]),
    "deep-sounding saying": wl([r"at its core", r"the real question is", r"a feature,? not a bug", r"in a world where", r"at the end of the day", r"the reality is", r"(?:that'?s|this is) the real (?:win|story|point|lesson|unlock)", r"and that changes everything", r"that'?s (?:it|the point)\.", r"full stop\."]),
    "arguing with no one": wl([r"a tempting approach would be", r"some might argue", r"you might think", r"one might assume", r"it'?s tempting to"]),
    "question answered at once": r"\b(?:so )?(?:what does this mean|why does this matter|the result|the answer|the catch|the takeaway)\?\s+[A-Z]",
    "inflated significance": wl([r"stands? as a testament", r"(?:is|serves as) a testament", r"marks? a pivotal", r"pivotal (?:moment|role|turning point)", r"(?:vital|crucial|pivotal|significant|key) role", r"indelible mark", r"underscor(?:es|ing) the importance", r"key turning point", r"reflects? broader", r"setting the stage for", r"enduring legacy"]),
    "promotional language": wl([r"nestled", r"boasts?", r"breathtaking", r"world-class", r"game-?chang(?:er|ing)", r"groundbreaking", r"rich (?:cultural )?heritage", r"must-visit", r"seamless(?:ly)?"]),
    "challenges-and-outlook ending": wl([r"despite (?:these|its|such) challenges", r"holds? (?:great|immense|significant) promise", r"remains an? (?:exciting|promising) (?:avenue|direction)", r"continues? to (?:thrive|evolve)", r"opens? (?:up )?new avenues", r"the future (?:looks|is) bright"]),
    "writing about the document": wl([r"in this (?:section|essay|article|post),? (?:we|i) (?:will|'ll)", r"let me walk you through", r"as (?:we'?ll|we will) see", r"the following (?:table|section) (?:compares|explores|outlines)", r"the rest of this (?:essay|paper|post) (?:explains|explores)"]),
}

TIER_A = ["delve[sd]?", "delving", "tapestry", "testament", "intricate", "intricacies", "meticulous(?:ly)?", "realm", "multifaceted",
          "underscor(?:e|es|ed|ing)", "showcas(?:e|es|ed|ing)", "pivotal", "vibrant", "embark(?:s|ed|ing)?", "beacon", "cornerstone",
          "bustling", "plethora", "myriad", "unwavering", "indelible", "garner(?:s|ed|ing)?", "commendable", "paramount",
          "cutting-edge", "revolutioni[sz](?:e|es|ed|ing)", "harness(?:es|ed|ing)?", "leverag(?:e|es|ed|ing)", "unlock(?:s|ed|ing)?",
          "unleash(?:es|ed|ing)?", "elevat(?:e|es|ed|ing)", "foster(?:s|ed|ing)?", "interplay", "endeavou?r(?:s)?", "bolster(?:s|ed|ing)?",
          "spearhead(?:s|ed|ing)?", "ever-evolving", "fast-paced", "synerg(?:y|ies)", "holistic", "symphony", "mosaic"]
TIER_B = ["crucial", "vital", "essential", "robust", "comprehensive", "notabl[ey]", "significantly", "enhanc(?:e|es|ed|ing)",
          "emphasi[sz](?:e|es|ed|ing)", "highlight(?:s|ed|ing)?", "ensur(?:e|es|ed|ing)", "align(?:s|ed)? with", "resonat(?:e|es|ed|ing)",
          "profound", "dynamic", "innovative", "novel", "streamlin(?:e|es|ed|ing)", "insights?", "invaluable", "valuable",
          "facilitat(?:e|es|ed|ing)", "utili[sz](?:e|es|ed|ing)", "nuanced", "landscape", "navigat(?:e|es|ed|ing)", "journey",
          "additionally", "moreover", "furthermore", "underexplored", "empower(?:s|ed|ing)?"]
TIER_C = [r"load-bearing", r"gated on", r"footguns?", r"quietly", r"genuinely", r"honestly", r"worth flagging", r"worth noting",
          r"does the heavy lifting", r"doing a lot of work", r"first-class", r"sharp edges", r"the shape of", r"sits at the intersection",
          r"concretely", r"net effect", r"the interesting part", r"surfac(?:e|es|ed|ing) (?:the|this|that|an?|any)"]

TIER2 = {
    "copula avoidance": wl([r"serves? as(?: an?| the)?", r"stands? as", r"functions? as", r"acts? as a"]),
    "-ing tail": r",\s(?:highlighting|underscoring|reflecting|ensuring|fostering|showcasing|emphasi[sz]ing|contributing to|paving the way|demonstrating|illustrating|signaling|signalling|enabling|solidifying|reinforcing)\b",
    "borrowed authority": wl([r"experts (?:agree|argue|say|note)", r"studies (?:show|suggest)", r"research(?:ers)? (?:shows?|has shown|have noted)", r"a growing body of (?:literature|research|evidence)", r"observers have", r"it is widely (?:believed|accepted|recognized)"]),
    "vague association": wl([r"is (?:closely )?(?:linked|tied|associated) (?:to|with)", r"plays? a role in", r"has implications for"]),
    "hedge stack": wl([r"may potentially", r"could potentially", r"might potentially", r"could possibly", r"it is (?:important|worth|crucial) to note", r"it should be noted", r"it is worth mentioning", r"needless to say", r"it is pertinent to mention"]),
    "summary closer": r"(?:^|\n)\s*(?:In summary|In conclusion|Overall|Ultimately|To sum up|All in all)\b",
    "academic boilerplate": wl([r"in recent years", r"(?:has|have) garnered", r"(?:has|have) emerged as a", r"(?:attracted|gained) (?:increasing|significant|considerable) attention", r"sheds? light on", r"paves? the way", r"bridg(?:e|es|ing) the gap", r"a wide range of", r"remains? (?:largely )?(?:underexplored|understudied|an open challenge)", r"our contributions are (?:three|two|four)fold", r"extensive experiments (?:demonstrate|show)", r"effectiveness and superiority", r"to the best of our knowledge", r"through the lens of", r"challenges? dominant narratives", r"a poignant reminder", r"invites the reader", r"complex interplay"]),
    "lazy extreme": wl(["always", "never", "everyone", "nobody", "every single"]),
}

TIER3 = {
    "em/en dash": r"—|–|\s--\s|\s-\s",
    "curly quote": r"[‘’“”]",
    "empty adverb": wl(["really", "truly", "deeply", "fundamentally", "inherently", "incredibly", "crucially", "simply", "actually", "literally", "basically"]),
    "emoji": r"[\U0001F300-\U0001FAFF☀-➿]",
}


def find(pattern, text, flags=re.I | re.M):
    return [m for m in re.finditer(pattern, text, flags)]


def snippet(text, m, width=50):
    a = max(0, m.start() - width)
    b = min(len(text), m.end() + width)
    return re.sub(r"\s+", " ", text[a:b]).strip()

# ---------------------------------------------------------------- metrics

def mattr(words, window=100):
    if len(words) < window:
        return len(set(words)) / max(1, len(words))
    vals = []
    counts = Counter(words[:window])
    vals.append(len(counts) / window)
    for i in range(window, len(words)):
        counts[words[i]] += 1
        old = words[i - window]
        counts[old] -= 1
        if counts[old] == 0:
            del counts[old]
        vals.append(len(counts) / window)
    return statistics.mean(vals)


def metrics(text):
    clean = strip_code(text)
    words = [w.lower().replace("’", "'") for w in WORD.findall(clean)]
    n = max(1, len(words))
    sents = sentences(clean)
    lens = [len(WORD.findall(s)) for s in sents] or [0]
    paras = paragraphs(clean)
    per100 = lambda c: round(100 * c / n, 2)
    mean = statistics.mean(lens)
    sd = statistics.pstdev(lens) if len(lens) > 1 else 0
    openers = [WORD.findall(s)[0].lower() for s in sents if WORD.findall(s)]
    runs = sum(1 for i in range(2, len(openers)) if openers[i] == openers[i - 1] == openers[i - 2])
    return {
        "words": len(words),
        "sentences": len(sents),
        "paragraphs": len(paras),
        "sentence_len_mean": round(mean, 1),
        "sentence_len_sd": round(sd, 1),
        "sentence_len_cv": round(sd / mean, 2) if mean else 0,
        "short_sentences_pct": round(100 * sum(1 for l in lens if l <= 8) / max(1, len(lens)), 1),
        "long_sentences_pct": round(100 * sum(1 for l in lens if l >= 35) / max(1, len(lens)), 1),
        "paragraph_len_cv": round(statistics.pstdev([len(p.split()) for p in paras]) / statistics.mean([len(p.split()) for p in paras]), 2) if len(paras) > 1 else 0,
        "dashes_per100": per100(len(re.findall(r"—|–|\s--\s|\s-\s", clean))),
        "commas_per100": per100(clean.count(",")),
        "semicolons_per100": per100(clean.count(";")),
        "contractions_per100": per100(sum(1 for w in words if "'" in w and not w.endswith("'s"))),
        "first_person_per100": per100(sum(1 for w in words if w in {"i", "me", "my", "mine", "we", "us", "our", "ours"})),
        "function_word_share": round(sum(1 for w in words if w in FUNCTION_WORDS) / n, 3),
        "mean_word_len": round(statistics.mean([len(w) for w in words]) if words else 0, 2),
        "mattr_100": round(mattr(words), 3),
        "same_opener_runs": runs,
    }

# ---------------------------------------------------------------- scan

def scan(text, is_markdown=False):
    body = strip_quotes(strip_code(text))
    hits = {"T0": {}, "T1": {}, "T2": {}, "T3": {}}
    for name, pat in TIER0.items():
        if is_markdown and name == "markdown in prose":
            continue
        ms = find(pat, text)  # fingerprints count even inside code/quotes
        if ms:
            hits["T0"][name] = [snippet(text, m) for m in ms]
    for name, pat in TIER1.items():
        ms = find(pat, body)
        if ms:
            hits["T1"][name] = [snippet(body, m) for m in ms]
    for tier_name, words in (("AI vocabulary (A)", TIER_A), ("AI vocabulary (B)", TIER_B), ("newer-model register (C)", TIER_C)):
        ms = find(wl(words), body)
        if ms:
            c = Counter(m.group(0).lower() for m in ms)
            hits["T1" if tier_name.endswith("(A)") else "T2"][tier_name] = [f"{w} x{k}" for w, k in c.most_common()]
    for name, pat in TIER2.items():
        ms = find(pat, body)
        if ms:
            hits["T2"][name] = [snippet(body, m) for m in ms]
    # triads: "X, Y, and Z" with short items
    tri = find(r"\b(\w+(?: \w+)?), (\w+(?: \w+)?),? and (\w+(?: \w+)?)\b", body, re.M)
    if len(tri) >= 2:
        hits["T2"]["triads"] = [snippet(body, m, 20) for m in tri]
    for name, pat in TIER3.items():
        ms = find(pat, body)
        if ms:
            hits["T3"][name] = [snippet(body, m, 30) for m in ms]
    # cluster check for Tier B vocabulary per paragraph
    dense = []
    for p in paragraphs(body):
        k = len(find(wl(TIER_B), p))
        if k >= 3:
            dense.append(f"{k} Tier B words: {p[:90]}...")
    if dense:
        hits["T2"]["vocabulary clusters"] = dense
    return hits


def print_scan(hits, m):
    total = {t: sum(len(v) for v in hits[t].values()) for t in hits}
    print(f"Tells: T0 {total['T0']}  T1 {total['T1']}  T2 {total['T2']}  T3 {total['T3']}")
    labels = {"T0": "Tier 0 fingerprints (fix all)", "T1": "Tier 1 strong (fix on sight)",
              "T2": "Tier 2 medium (fix clusters)", "T3": "Tier 3 weak alone"}
    for t in ("T0", "T1", "T2", "T3"):
        if not hits[t]:
            continue
        print(f"\n== {labels[t]}")
        for name, items in hits[t].items():
            print(f"- {name} ({len(items)})")
            for s in items[:6]:
                print(f"    {s}")
            if len(items) > 6:
                print(f"    ... {len(items) - 6} more")
    print()
    print_metrics(m)


def print_metrics(m):
    print("== Voice metrics")
    for k, v in m.items():
        print(f"  {k:24} {v}")
    notes = []
    if m["sentence_len_cv"] and m["sentence_len_cv"] < 0.35 and m["sentences"] >= 8:
        notes.append("sentence lengths are uniform (low CV): rhythm may read as metronomic")
    if m["dashes_per100"] > 0.5:
        notes.append("dash rate is high for most human prose; compare with the author sample")
    if m["mattr_100"] > 0.78 and m["words"] >= 300:
        notes.append("lexical diversity is high: vocabulary may be over-varied; repeat key terms, use common words")
    if m["mean_word_len"] > 5.2 and m["words"] >= 150:
        notes.append("words are long on average: plainer, shorter words read as more human")
    if m["function_word_share"] < 0.40 and m["words"] >= 150:
        notes.append("few small function words (the, of, it, was...): prose may be over-compressed")
    if m["same_opener_runs"]:
        notes.append("three or more sentences in a row open with the same word")
    for n in notes:
        print(f"  note: {n}")

# ---------------------------------------------------------------- compare

def facts(text):
    t = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    nums = set(re.findall(r"(?<![\w.])[-+]?\d+(?:[.,]\d+)*%?", t))
    cites = set(re.findall(r"\[[\d,\s–-]+\]|\([A-Z][A-Za-z'\-]+(?: et al\.)?(?:,| and| &)?[^()]{0,40}?\d{4}[a-z]?\)|\(\s*(?:p\.\s*|pp\.\s*)?\d+(?:[-–]\d+)?\s*\)|\\cite[pt]?\{[^}]+\}", t))
    quotes = set(q.strip() for q in re.findall(r'"([^"\n]{12,400})"', t))
    names = set(re.findall(r"\b[A-Z][a-z]+(?:[ ]+[A-Z][a-z]+)+\b", t))
    acronyms = set(re.findall(r"\b[A-Z]{2,}[A-Za-z0-9-]*\b", t))
    return {"numbers": nums, "citations": cites, "quotes": quotes, "names": names, "acronyms": acronyms}


def compare(a, b):
    fa, fb = facts(a), facts(b)
    out = {}
    for k in fa:
        missing = sorted(x for x in fa[k] if x not in fb[k] and (k != "names" or x not in b))
        added = sorted(x for x in fb[k] if x not in fa[k] and (k != "names" or x not in a))
        out[k] = {"missing": missing, "added": added}
    return out


def print_compare(res):
    bad = False
    for k, v in res.items():
        if v["missing"] or (v["added"] and k in ("numbers", "citations", "quotes")):
            bad = True
        print(f"== {k}: {len(v['missing'])} missing, {len(v['added'])} added")
        for x in v["missing"][:20]:
            print(f"  - missing: {x}")
        for x in v["added"][:20]:
            print(f"  + added:   {x}")
    print("\nIntegrity:", "CHECK THE ITEMS ABOVE" if bad else "numbers, citations and quotes unchanged")
    return bad

# ---------------------------------------------------------------- main

def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    if len(argv) < 2 or argv[0] not in {"scan", "profile", "compare"}:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "compare":
        if len(argv) < 3:
            print(__doc__)
            return 2
        res = compare(read_text(argv[1]), read_text(argv[2]))
        if as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
        return 1 if print_compare(res) else 0
    text = read_text(argv[1])
    m = metrics(text)
    if cmd == "profile":
        if as_json:
            print(json.dumps(m, indent=2))
        else:
            print_metrics(m)
        return 0
    hits = scan(text, is_markdown=argv[1].lower().endswith((".md", ".markdown")))
    if as_json:
        print(json.dumps({"hits": hits, "metrics": m}, indent=2, ensure_ascii=False))
    else:
        print_scan(hits, m)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
