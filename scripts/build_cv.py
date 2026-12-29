"""Build an ATS-friendly, single-column CV (.docx) from cv.json.

Usage: python build_cv.py cv.json Output-CV.docx [--photo photo.jpg]

--photo adds a floating photo at the top right (for direct-to-recruiter copies; the
ATS upload copy should be built without it).
"""
import json
import sys

from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

PAGES = {"A4": (Cm(21.0), Cm(29.7)), "Letter": (Cm(21.59), Cm(27.94))}
ACCENT = RGBColor(0x1F, 0x3A, 0x5F)
DARK = RGBColor(0x22, 0x22, 0x22)
DEFAULT_ORDER = ["summary", "skills", "experience", "education", "certifications", "extra"]


def set_style_font(style, name, size, bold=None, italic=None, color=DARK, lang=None):
    style.font.name = name
    style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic
    style.font.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    # Theme font attributes would override the explicit font, so remove them.
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        rfonts.attrib.pop(qn(attr), None)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), name)
    if lang:
        el = rpr.find(qn("w:lang"))
        if el is None:
            el = OxmlElement("w:lang")
            rpr.append(el)
        el.set(qn("w:val"), lang)


def add_bottom_border(style):
    ppr = style.element.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "8A9BB0")
    bdr.append(bottom)
    ppr.append(bdr)


def spacing(par_or_style, before=0, after=2, keep_next=False):
    pf = par_or_style.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if keep_next:
        pf.keep_with_next = True


class CV:
    def __init__(self, data):
        self.d = data
        s = data.get("settings", {})
        self.font = s.get("font", "Calibri")
        self.size = float(s.get("body_size", 10.5))
        self.lang = s.get("lang", "en-GB")
        self.order = s.get("order", DEFAULT_ORDER)
        self.doc = Document()
        sec = self.doc.sections[0]
        sec.page_width, sec.page_height = PAGES.get(s.get("page", "A4"), PAGES["A4"])
        for side in ("left_margin", "right_margin"):
            setattr(sec, side, Cm(1.9))
        sec.top_margin = sec.bottom_margin = Cm(float(s.get("margin_tb_cm", 1.6)))
        self.width = sec.page_width - sec.left_margin - sec.right_margin
        self._styles()

    def _styles(self):
        st = self.doc.styles
        normal = st["Normal"]
        set_style_font(normal, self.font, self.size, lang=self.lang)
        spacing(normal, 0, 2)
        normal.paragraph_format.line_spacing = 1.08

        h = st["Heading 1"]
        set_style_font(h, self.font, self.size + 1.5, bold=True, italic=False, color=ACCENT)
        spacing(h, 10, 4, keep_next=True)
        add_bottom_border(h)

        lb = st["List Bullet"]
        set_style_font(lb, self.font, self.size)
        spacing(lb, 0, 1.5)

    # -- helpers ---------------------------------------------------------
    def para(self, text="", style=None, bold=False, italic=False, size=None, after=2, before=0):
        p = self.doc.add_paragraph(style=style)
        if text:
            r = p.add_run(text)
            r.bold = bold
            r.italic = italic
            if size:
                r.font.size = Pt(size)
        spacing(p, before, after)
        return p

    def left_right(self, left, right, before=0, after=0, bold_left=True):
        p = self.doc.add_paragraph()
        p.paragraph_format.tab_stops.add_tab_stop(self.width, WD_TAB_ALIGNMENT.RIGHT)
        r = p.add_run(left)
        r.bold = bold_left
        if right:
            p.add_run("\t" + right)
        spacing(p, before, after, keep_next=True)
        return p

    def heading(self, text):
        self.doc.add_paragraph(text, style="Heading 1")

    def bullets(self, items):
        for b in items:
            if b and b.strip():
                self.doc.add_paragraph(b.strip(), style="List Bullet")

    def float_photo(self, par, path, width_cm=2.4):
        """Put a photo at the top right as a floating picture (square wrap), so body text stays one column.
        Width is fixed; height follows the photo's own aspect ratio so the face is never stretched."""
        run = par.add_run()
        run.add_picture(path, width=Cm(width_cm))
        inline = run._r.find(".//" + qn("wp:inline"))
        ext = inline.find(qn("wp:extent"))
        cx, cy = ext.get("cx"), ext.get("cy")
        anchor = OxmlElement("wp:anchor")
        for k, v in {"distT": "0", "distB": "0", "distL": "114300", "distR": "0", "simplePos": "0",
                     "relativeHeight": "251659264", "behindDoc": "0", "locked": "0",
                     "layoutInCell": "1", "allowOverlap": "0"}.items():
            anchor.set(k, v)
        sp = OxmlElement("wp:simplePos"); sp.set("x", "0"); sp.set("y", "0"); anchor.append(sp)
        for tag, rel, align in (("wp:positionH", "margin", "right"), ("wp:positionV", "margin", None)):
            pos = OxmlElement(tag); pos.set("relativeFrom", rel)
            if align:
                a = OxmlElement("wp:align"); a.text = align; pos.append(a)
            else:
                o = OxmlElement("wp:posOffset"); o.text = "0"; pos.append(o)
            anchor.append(pos)
        e = OxmlElement("wp:extent"); e.set("cx", cx); e.set("cy", cy); anchor.append(e)
        ee = OxmlElement("wp:effectExtent")
        for k in ("l", "t", "r", "b"):
            ee.set(k, "0")
        anchor.append(ee)
        anchor.append(OxmlElement("wp:wrapSquare")); anchor[-1].set("wrapText", "left")
        for child in list(inline):
            if child.tag in (qn("wp:docPr"), qn("wp:cNvGraphicFramePr"), qn("a:graphic")):
                anchor.append(child)
        inline.getparent().replace(inline, anchor)

    # -- sections --------------------------------------------------------
    def header(self):
        d = self.d
        line = lambda pt: pt * 1.2 * 1.08  # rendered line height in points
        p = self.para(d["name"], bold=True, size=self.size + 9, after=1)
        used = line(self.size + 9) + 1
        photo_h = 0
        if d.get("photo"):
            from PIL import Image
            w_cm = float(d.get("settings", {}).get("photo_cm", 2.4))
            with Image.open(d["photo"]) as im:
                photo_h = w_cm * im.height / im.width * 28.35  # points
            self.float_photo(p, d["photo"], w_cm)
        last = p
        if d.get("headline"):
            last = self.para(d["headline"], size=self.size + 1.5, after=2)
            used += line(self.size + 1.5) + 2
        if d.get("contact"):
            last = self.para("  |  ".join(d["contact"]), after=1)
            used += line(self.size) + 1
        if d.get("details"):
            last = self.para("  |  ".join(d["details"]), after=2)
            used += line(self.size) + 2
        if photo_h:
            # Move the name block down so it ends level with the bottom of the photo (no empty gap
            # under the contact line), and keep the first heading just below the photo so its rule
            # runs the full width. The photo stays anchored at the top margin.
            spare = max(0, photo_h - used - 4)
            p.paragraph_format.space_before = Pt(spare)
            last.paragraph_format.space_after = Pt(max(2, photo_h - used - spare + 4))

    def summary(self):
        if self.d.get("summary"):
            self.heading("Professional Summary")
            self.para(self.d["summary"].strip())

    def skills(self):
        sk = self.d.get("skills")
        if not sk:
            return
        self.heading("Core Skills")
        if isinstance(sk[0], dict):
            for g in sk:
                p = self.doc.add_paragraph()
                p.add_run(g["group"] + ": ").bold = True
                p.add_run(", ".join(g["items"]))
                spacing(p, 0, 2)
        else:
            self.para("  |  ".join(sk))

    def experience(self):
        jobs = self.d.get("experience") or []
        earlier = self.d.get("earlier_experience") or []
        if not jobs and not earlier:
            return
        self.heading("Work Experience")
        for i, j in enumerate(jobs):
            dates = " – ".join(x for x in (j.get("start"), j.get("end")) if x)
            t = self.left_right(j["title"], dates, before=0 if i == 0 else 7)
            if j.get("page_break_before"):
                t.paragraph_format.page_break_before = True
                t.paragraph_format.space_before = Pt(0)
            where = ", ".join(x for x in (j.get("company"), j.get("location")) if x)
            p = self.para(where, after=1)
            p.paragraph_format.keep_with_next = True
            if j.get("context"):
                p = self.para(j["context"], italic=True, size=self.size - 0.5, after=1)
                p.paragraph_format.keep_with_next = True
            self.bullets(j.get("bullets", []))
        if earlier:
            self.para("Earlier Experience", bold=True, before=7, after=1).paragraph_format.keep_with_next = True
            self.bullets(earlier)

    def education(self):
        ed = self.d.get("education") or []
        if not ed:
            return
        self.heading("Education")
        for i, e in enumerate(ed):
            self.left_right(e["degree"], e.get("year", ""), before=0 if i == 0 else 4)
            where = ", ".join(x for x in (e.get("institution"), e.get("location")) if x)
            if where:
                self.para(where, after=1)
            if e.get("note"):
                self.para(e["note"], after=1)

    def certifications(self):
        c = self.d.get("certifications") or []
        if c:
            self.heading("Certifications")
            self.bullets(c)

    def extra(self):
        for sec in self.d.get("extra") or []:
            if not sec.get("items"):
                continue
            self.heading(sec["heading"])
            if sec.get("inline"):
                self.para("  |  ".join(sec["items"]))
            else:
                self.bullets(sec["items"])

    def build(self, out):
        self.header()
        for key in self.order:
            getattr(self, key)()
        cp = self.doc.core_properties
        cp.title = f"{self.d['name']} CV"
        cp.author = self.d["name"]
        cp.comments = ""
        self.doc.save(out)


def main():
    args = sys.argv[1:]
    photo = None
    if "--photo" in args:
        i = args.index("--photo")
        photo = args[i + 1]
        del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    with open(args[0], encoding="utf-8") as f:
        data = json.load(f)
    if photo:
        data["photo"] = photo
    CV(data).build(args[1])
    print("Saved", args[1])


if __name__ == "__main__":
    main()
