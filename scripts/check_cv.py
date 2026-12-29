"""ATS CV checks.

  python check_cv.py text  <file.docx>   plain-text view in reading order (what an ATS sees)
  python check_cv.py audit <file.docx>   layout problems that break ATS parsing
  python check_cv.py lint  <cv.json>     wording checks: AI-style words, repeated verbs, dates...
"""
import json
import re
import sys
from collections import Counter

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

# ---------------------------------------------------------------- docx text
def _par_text(p):
    out = []
    for node in p.iter():
        if node.tag == W + "t":
            out.append(node.text or "")
        elif node.tag == W + "tab" and node.getparent().tag == W + "r":
            out.append("\t")
        elif node.tag in (W + "br", W + "cr"):
            out.append("\n")
    return "".join(out)


def body_text(doc):
    lines = []
    for child in doc.element.body.iterchildren():
        if child.tag == W + "p":
            lines.append(_par_text(child))
        elif child.tag == W + "tbl":
            for row in child.iter(W + "tr"):
                cells = [" ".join(_par_text(p) for p in c.iter(W + "p")) for c in row.iter(W + "tc")]
                lines.append(" | ".join(cells))
    return lines


def header_footer_text(doc):
    out = []
    for s in doc.sections:
        for part, label in ((s.header, "HEADER"), (s.footer, "FOOTER")):
            if part.is_linked_to_previous and out:
                continue
            t = " ".join(_par_text(p) for p in part._element.iter(W + "p")).strip()
            if t:
                out.append((label, t))
    return out


def cmd_text(path):
    from docx import Document
    doc = Document(path)
    for label, t in header_footer_text(doc):
        print(f"[{label}] {t}")
    for line in body_text(doc):
        print(line.replace("\t", "    "))


def cmd_audit(path):
    from docx import Document
    doc = Document(path)
    body = doc.element.body
    xml = body.xml
    results = []

    def check(cid, ok, msg_fail, msg_ok):
        results.append(("PASS" if ok else "FAIL", cid, msg_ok if ok else msg_fail))

    n_tables = len(list(body.iter(W + "tbl")))
    check("B2", n_tables == 0, f"{n_tables} table(s) found; ATS often scrambles or drops table text", "No tables")
    n_tb = xml.count("txbxContent")
    check("B3", n_tb == 0, f"{n_tb} text box(es) found; text in boxes is often skipped", "No text boxes")
    n_img = xml.count("<w:drawing") + xml.count("<w:pict")
    check("B5", n_img == 0, f"{n_img} image/shape(s) found (photo, icon, logo or chart)", "No images or shapes")
    hf = header_footer_text(doc)
    check("B4", not hf, "Text in header/footer: " + "; ".join(t for _, t in hf)[:200],
          "Header and footer are empty")
    cols = [c.get(W + "num") for c in body.iter(W + "cols") if c.get(W + "num")]
    multi = [c for c in cols if c and int(c) > 1]
    check("B1", not multi, f"Section set to {multi[0] if multi else ''} columns", "Single column")

    fonts = Counter()
    for r in body.iter(W + "rFonts"):
        f = r.get(W + "ascii")
        if f:
            fonts[f] += 1
    for st in doc.styles:
        try:
            if st.font and st.font.name:
                fonts[st.font.name] += 0
        except Exception:
            pass
    used = sorted({f for f, n in fonts.items() if n > 0})
    check("C1", len(used) <= 2, f"Many fonts in use: {', '.join(used)}",
          f"Fonts: {', '.join(used) or 'style default'}")

    lines = [l for l in body_text(doc) if l.strip()]
    odd = [l for l in lines if re.search(r"[✓✔★☆➤➜►\U0001F300-\U0001FAFF]", l)]
    check("B8", not odd, f"Special symbols/emoji in {len(odd)} line(s), e.g. {odd[0][:60].replace(chr(10), ' / ') if odd else ''}",
          "No special symbols")
    heads = [p.text for p in doc.paragraphs if p.style.name.startswith("Heading")]
    check("C6", bool(heads), "No Word heading styles used for section titles",
          f"Heading styles: {', '.join(heads)}")
    standard = {"professional summary", "summary", "profile", "core skills", "skills", "key skills",
                "technical skills", "work experience", "professional experience", "experience",
                "employment history", "education", "certifications", "licenses and certifications",
                "projects", "languages", "awards", "volunteer experience", "publications",
                "training", "earlier experience"}
    odd_heads = [h for h in heads if h.strip().lower() not in standard]
    check("D1", not odd_heads, f"Non-standard headings: {', '.join(odd_heads)}", "Standard heading names")
    low = " ".join(lines).lower()
    junk = [x for x in ("curriculum vitae", "references available") if x in low]
    junk += [l.strip() for l in lines if re.fullmatch(r"(career )?objective:?", l.strip().lower())]
    check("D3", not junk, f"Remove: {', '.join(junk)}", "No CV title, objective or references line")
    words = sum(len(l.split()) for l in lines)
    results.append(("INFO", "A5", f"{words} words (roughly {max(1, round(words / 450))} page(s))"))

    for status, cid, msg in results:
        print(f"{status:4}  {cid:3}  {msg}")
    fails = sum(1 for s, _, _ in results if s == "FAIL")
    print(f"\n{fails} problem(s) found." if fails else "\nLayout checks passed.")


# ---------------------------------------------------------------- lint
AI_WORDS = [
    "spearhead", "orchestrat", "leverag", "harness", "delve", "champion", "revolutioniz", "revolutionis",
    "catalyz", "catalys", "synerg", "foster", "navigat", "elevat", "empower", "pioneer", "streamlin",
    "results-driven", "results driven", "detail-oriented", "highly motivated", "dynamic", "passionate",
    "go-getter", "team player", "self-starter", "hard-working", "hardworking", "proactive",
    "outside the box", "best-in-class", "proven track record", "seasoned", "extensive experience",
    "robust", "cutting-edge", "cutting edge", "seamless", "holistic", "innovative", "fast-paced",
    "a testament to", "pivotal", "ever-evolving", "landscape", "responsible for", "duties included",
    "helped with", "worked on", "utiliz", "utilis", "meticulous", "adept", "transformative",
    "drive operational excellence", "operational excellence", "value-add", "world-class", "thrive",
]
MONTHS = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"
DATE_RE = re.compile(rf"^({MONTHS}) \d{{4}}$")


def cmd_lint(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    warns, infos = [], []

    texts = []  # (where, text)
    if d.get("summary"):
        texts.append(("summary", d["summary"]))
    bullets = []
    for j in d.get("experience") or []:
        for b in j.get("bullets", []):
            where = f"{j.get('title')} @ {j.get('company')}"
            texts.append((where, b))
            bullets.append((where, b))

    # AI-style words
    for where, t in texts:
        low = t.lower()
        hits = [w for w in AI_WORDS if w in low]
        if hits:
            warns.append(f"G2   AI/buzzword ({', '.join(hits)}) in [{where}]: {t[:90]}")

    # first person
    for where, t in texts:
        if re.search(r"\b(I|me|my|myself)\b", t):
            warns.append(f"J    First-person pronoun in [{where}]: {t[:90]}")

    # verbs
    firsts = [re.sub(r"[^a-z\-]", "", b.split()[0].lower()) for _, b in bullets if b.split()]
    for verb, n in Counter(firsts).items():
        if n > 2:
            warns.append(f"G1.2 Bullet verb '{verb}' starts {n} bullets (max 2)")
    for a, b in zip(firsts, firsts[1:]):
        if a == b:
            warns.append(f"G1.2 Two bullets in a row start with '{a}'")

    # shape sameness
    shaped = sum(1 for _, b in bullets if re.search(r",\s*(resulting in|leading to|which resulted)", b.lower()))
    if bullets and shaped / len(bullets) > 0.3:
        warns.append(f"G1.3 {shaped} of {len(bullets)} bullets use the 'X, resulting in Y' shape; vary them")

    # length
    for where, b in bullets:
        if len(b) > 230:
            warns.append(f"F3   Long bullet ({len(b)} chars) in [{where}]: {b[:70]}...")

    # em dashes
    all_text = json.dumps(d, ensure_ascii=False)
    em = all_text.count("—")
    if em > 3:
        warns.append(f"G1.7 {em} em dashes; keep to 3 or fewer")

    # dates
    for j in d.get("experience") or []:
        for k in ("start", "end"):
            v = (j.get(k) or "").strip()
            if v and v != "Present" and not DATE_RE.match(v):
                warns.append(f"F3   Date '{v}' in [{j.get('title')}] is not 'Mon YYYY' or 'Present'")

    # summary
    s = d.get("summary", "")
    wc = len(s.split())
    if s and not 35 <= wc <= 95:
        warns.append(f"F1   Summary is {wc} words; aim for 40-90 (3-4 lines)")
    if not s:
        warns.append("F1   No summary")

    # skills
    sk = d.get("skills") or []
    n_sk = sum(len(g["items"]) for g in sk) if sk and isinstance(sk[0], dict) else len(sk)
    if not 8 <= n_sk <= 18:
        warns.append(f"F2   {n_sk} skills; aim for 8-15")

    # repeated words (keyword stuffing)
    words = re.findall(r"[a-z][a-z\-]{4,}", " ".join(t for _, t in texts).lower())
    stop = {"their", "which", "across", "within", "years", "about", "while", "these", "after", "before",
            "other", "under", "where", "there", "first", "using", "through"}
    for w, n in Counter(words).most_common(10):
        if n > 4 and w not in stop:
            infos.append(f"I4   '{w}' appears {n} times; check it isn't stuffed")

    with_num = sum(1 for _, b in bullets if re.search(r"\d", b))
    infos.append(f"F3   {with_num} of {len(bullets)} bullets contain a number")

    for w in warns:
        print("WARN ", w)
    for i in infos:
        print("INFO ", i)
    print(f"\n{len(warns)} warning(s).")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("text", "audit", "lint"):
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    {"text": cmd_text, "audit": cmd_audit, "lint": cmd_lint}[sys.argv[1]](sys.argv[2])


if __name__ == "__main__":
    main()
